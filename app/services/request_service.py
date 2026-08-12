"""Regras de negócio do Projeto Atlas.

Este módulo concentra toda a lógica de validação, cálculo de prioridade,
controle de duplicidade e transições de status das solicitações de
atendimento. Os routers apenas orquestram chamadas a estas funções.
"""

import re
from datetime import date, datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.enums import RequestPriority, RequestStatus
from app.exceptions import (
    DuplicateActiveRequestError,
    InvalidRequestDataError,
    InvalidStatusTransitionError,
    RequestNotFoundError,
)
from app.models import RequestHistory, ServiceRequest
from app.schemas import ServiceRequestCreate, StatusUpdateRequest

# Status considerados "ativos" para fins de checagem de duplicidade.
ACTIVE_STATUSES = (RequestStatus.OPEN, RequestStatus.IN_ANALYSIS)

# Transições de status permitidas no fluxo de atendimento.
ALLOWED_TRANSITIONS: dict[RequestStatus, tuple[RequestStatus, ...]] = {
    RequestStatus.OPEN: (RequestStatus.IN_ANALYSIS, RequestStatus.CANCELED),
    RequestStatus.IN_ANALYSIS: (RequestStatus.RESOLVED, RequestStatus.CANCELED),
    RequestStatus.RESOLVED: (),
    RequestStatus.CANCELED: (),
}

# Ordem de prioridade da mais alta para a mais baixa, usada na ordenação da listagem.
PRIORITY_ORDER: dict[RequestPriority, int] = {
    RequestPriority.CRITICAL: 0,
    RequestPriority.HIGH: 1,
    RequestPriority.MEDIUM: 2,
    RequestPriority.LOW: 3,
}

MIN_CANCELLATION_REASON_LENGTH = 10


def _normalize_document(raw_document: str) -> str:
    """Remove espaços e caracteres não numéricos do documento do cidadão."""
    return re.sub(r"\D", "", raw_document or "")


def _normalize_service_name(raw_service_name: str) -> str:
    """Remove espaços extras no início e no fim do nome do serviço."""
    return (raw_service_name or "").strip()


def _calculate_priority(impact: int, urgency: int) -> RequestPriority:
    """Calcula a prioridade da solicitação a partir da soma de impacto e urgência.

    | Soma   | Prioridade |
    |--------|------------|
    | 2 a 3  | LOW        |
    | 4 a 6  | MEDIUM     |
    | 7 a 8  | HIGH       |
    | 9 a 10 | CRITICAL   |
    """
    total = impact + urgency
    if total <= 3:
        return RequestPriority.LOW
    if total <= 6:
        return RequestPriority.MEDIUM
    if total <= 8:
        return RequestPriority.HIGH
    return RequestPriority.CRITICAL


def _validate_creation_data(
    citizen_document: str, service_name: str, description: str, impact: int, urgency: int, due_date: date
) -> None:
    """Valida os dados de uma solicitação nova, levantando InvalidRequestDataError caso inválidos."""
    if len(citizen_document) != 11:
        raise InvalidRequestDataError(
            "O documento do cidadão deve conter exatamente 11 dígitos numéricos."
        )

    if not service_name:
        raise InvalidRequestDataError("O nome do serviço não pode ser vazio.")
    if not (3 <= len(service_name) <= 100):
        raise InvalidRequestDataError("O nome do serviço deve ter entre 3 e 100 caracteres.")

    if not (10 <= len(description) <= 500):
        raise InvalidRequestDataError("A descrição deve ter entre 10 e 500 caracteres.")

    if not (1 <= impact <= 5):
        raise InvalidRequestDataError("O impacto deve ser um valor entre 1 e 5.")
    if not (1 <= urgency <= 5):
        raise InvalidRequestDataError("A urgência deve ser um valor entre 1 e 5.")

    if due_date < datetime.now(timezone.utc).date():
        raise InvalidRequestDataError("O prazo (due_date) não pode estar no passado.")


def _has_active_duplicate(db: Session, citizen_document: str, service_name: str) -> bool:
    """Verifica se já existe solicitação ativa (OPEN/IN_ANALYSIS) do mesmo cidadão e serviço."""
    normalized_service_name = service_name.strip().lower()
    stmt = select(ServiceRequest).where(
        ServiceRequest.citizen_document == citizen_document,
        ServiceRequest.status.in_(ACTIVE_STATUSES),
    )
    existing_requests = db.execute(stmt).scalars().all()
    return any(
        existing.service_name.strip().lower() == normalized_service_name
        for existing in existing_requests
    )


def create_request(db: Session, payload: ServiceRequestCreate) -> ServiceRequest:
    """Cria uma nova solicitação de atendimento, aplicando todas as regras de abertura."""
    citizen_document = _normalize_document(payload.citizen_document)
    service_name = _normalize_service_name(payload.service_name)
    description = payload.description.strip()

    _validate_creation_data(
        citizen_document=citizen_document,
        service_name=service_name,
        description=description,
        impact=payload.impact,
        urgency=payload.urgency,
        due_date=payload.due_date,
    )

    if _has_active_duplicate(db, citizen_document, service_name):
        raise DuplicateActiveRequestError(
            "Já existe uma solicitação ativa (OPEN ou IN_ANALYSIS) para este cidadão e serviço."
        )

    priority = _calculate_priority(payload.impact, payload.urgency)

    service_request = ServiceRequest(
        citizen_document=citizen_document,
        service_name=service_name,
        description=description,
        impact=payload.impact,
        urgency=payload.urgency,
        priority=priority,
        due_date=payload.due_date,
        status=RequestStatus.OPEN,
    )
    db.add(service_request)
    db.flush()

    db.add(
        RequestHistory(
            request_id=service_request.id,
            action="REQUEST_CREATED",
            previous_status=None,
            new_status=RequestStatus.OPEN,
            details="Solicitação criada.",
        )
    )

    db.commit()
    db.refresh(service_request)
    return service_request


def get_request(db: Session, request_id: int) -> ServiceRequest:
    """Busca uma solicitação pelo id, levantando RequestNotFoundError se não existir."""
    service_request = db.get(ServiceRequest, request_id)
    if service_request is None:
        raise RequestNotFoundError(request_id)
    return service_request


def list_requests(
    db: Session,
    status: RequestStatus | None = None,
    priority: RequestPriority | None = None,
    citizen_document: str | None = None,
    service_name: str | None = None,
    due_date_from: date | None = None,
    due_date_to: date | None = None,
) -> list[ServiceRequest]:
    """Lista solicitações aplicando filtros opcionais e ordenação por prioridade, prazo e criação."""
    stmt = select(ServiceRequest)

    if status is not None:
        stmt = stmt.where(ServiceRequest.status == status)
    if priority is not None:
        stmt = stmt.where(ServiceRequest.priority == priority)
    if citizen_document is not None:
        stmt = stmt.where(ServiceRequest.citizen_document == _normalize_document(citizen_document))
    if service_name is not None:
        stmt = stmt.where(ServiceRequest.service_name.ilike(service_name.strip()))
    if due_date_from is not None:
        stmt = stmt.where(ServiceRequest.due_date >= due_date_from)
    if due_date_to is not None:
        stmt = stmt.where(ServiceRequest.due_date <= due_date_to)

    results = list(db.execute(stmt).scalars().all())

    results.sort(
        key=lambda r: (
            PRIORITY_ORDER[RequestPriority(r.priority)],
            r.due_date,
            r.created_at,
        )
    )
    return results


def get_history(db: Session, request_id: int) -> list[RequestHistory]:
    """Retorna o histórico de uma solicitação em ordem cronológica."""
    get_request(db, request_id)
    stmt = (
        select(RequestHistory)
        .where(RequestHistory.request_id == request_id)
        .order_by(RequestHistory.created_at)
    )
    return list(db.execute(stmt).scalars().all())


def update_status(db: Session, request_id: int, payload: StatusUpdateRequest) -> ServiceRequest:
    """Aplica uma transição de status a uma solicitação, validando as regras de transição."""
    service_request = get_request(db, request_id)
    current_status = RequestStatus(service_request.status)
    new_status = payload.new_status

    if new_status == current_status:
        raise InvalidStatusTransitionError(
            f"A solicitação já está no status '{current_status.value}'."
        )

    allowed_next_statuses = ALLOWED_TRANSITIONS.get(current_status, ())
    if new_status not in allowed_next_statuses:
        raise InvalidStatusTransitionError(
            f"Não é permitido alterar o status de '{current_status.value}' para '{new_status.value}'."
        )

    details = None
    if new_status == RequestStatus.CANCELED:
        reason = (payload.cancellation_reason or "").strip()
        if len(reason) < MIN_CANCELLATION_REASON_LENGTH:
            raise InvalidRequestDataError(
                f"O motivo do cancelamento deve ter pelo menos {MIN_CANCELLATION_REASON_LENGTH} caracteres."
            )
        details = reason

    service_request.status = new_status
    db.add(
        RequestHistory(
            request_id=service_request.id,
            action="STATUS_CHANGED",
            previous_status=current_status,
            new_status=new_status,
            details=details,
        )
    )

    db.commit()
    db.refresh(service_request)
    return service_request
