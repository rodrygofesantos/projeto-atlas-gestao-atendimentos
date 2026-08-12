"""Endpoints de criação, consulta, atualização de status e histórico de solicitações."""

from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.enums import RequestPriority, RequestStatus
from app.exceptions import (
    DuplicateActiveRequestError,
    InvalidRequestDataError,
    InvalidStatusTransitionError,
    RequestNotFoundError,
)
from app.schemas import (
    RequestHistoryRead,
    ServiceRequestCreate,
    ServiceRequestRead,
    StatusUpdateRequest,
)
from app.services import request_service

router = APIRouter(prefix="/requests", tags=["requests"])


@router.post(
    "",
    response_model=ServiceRequestRead,
    status_code=status.HTTP_201_CREATED,
    summary="Cria uma nova solicitação de atendimento",
)
def create_request(payload: ServiceRequestCreate, db: Session = Depends(get_db)) -> ServiceRequestRead:
    """Cria uma solicitação aplicando as regras de abertura e cálculo de prioridade."""
    try:
        return request_service.create_request(db, payload)
    except DuplicateActiveRequestError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    except InvalidRequestDataError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc


@router.get(
    "",
    response_model=list[ServiceRequestRead],
    summary="Lista solicitações com filtros opcionais",
)
def list_requests(
    db: Session = Depends(get_db),
    status_filter: RequestStatus | None = Query(default=None, alias="status"),
    priority: RequestPriority | None = Query(default=None),
    citizen_document: str | None = Query(default=None),
    service_name: str | None = Query(default=None),
    due_date_from: date | None = Query(default=None),
    due_date_to: date | None = Query(default=None),
) -> list[ServiceRequestRead]:
    """Lista solicitações ordenadas por prioridade, prazo e data de criação."""
    return request_service.list_requests(
        db,
        status=status_filter,
        priority=priority,
        citizen_document=citizen_document,
        service_name=service_name,
        due_date_from=due_date_from,
        due_date_to=due_date_to,
    )


@router.get(
    "/{request_id}",
    response_model=ServiceRequestRead,
    summary="Consulta uma solicitação específica",
)
def get_request(request_id: int, db: Session = Depends(get_db)) -> ServiceRequestRead:
    """Retorna os dados de uma solicitação pelo id."""
    try:
        return request_service.get_request(db, request_id)
    except RequestNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.patch(
    "/{request_id}/status",
    response_model=ServiceRequestRead,
    summary="Altera o status de uma solicitação",
)
def update_request_status(
    request_id: int, payload: StatusUpdateRequest, db: Session = Depends(get_db)
) -> ServiceRequestRead:
    """Aplica uma transição de status válida, registrando o histórico correspondente."""
    try:
        return request_service.update_status(db, request_id, payload)
    except RequestNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    except InvalidStatusTransitionError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc
    except InvalidRequestDataError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc


@router.get(
    "/{request_id}/history",
    response_model=list[RequestHistoryRead],
    summary="Consulta o histórico de uma solicitação",
)
def get_request_history(request_id: int, db: Session = Depends(get_db)) -> list[RequestHistoryRead]:
    """Retorna o histórico cronológico de uma solicitação."""
    try:
        return request_service.get_history(db, request_id)
    except RequestNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
