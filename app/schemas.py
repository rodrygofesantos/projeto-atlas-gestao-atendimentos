"""Schemas Pydantic para validação de entrada e formatação de saída da API."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field

from app.enums import RequestPriority, RequestStatus


class ServiceRequestCreate(BaseModel):
    """Dados aceitos para a criação de uma nova solicitação de atendimento.

    Observação: `priority` e `status` não são aceitos aqui, pois são
    calculados/definidos pelo sistema (ver app/services/request_service.py).
    """

    citizen_document: str = Field(
        ..., description="Documento do cidadão (CPF), somente dígitos ou com máscara."
    )
    service_name: str = Field(..., description="Nome do serviço solicitado.")
    description: str = Field(..., description="Descrição detalhada da solicitação.")
    impact: int = Field(..., description="Impacto do atendimento, de 1 (mínimo) a 5 (máximo).")
    urgency: int = Field(..., description="Urgência do atendimento, de 1 (mínima) a 5 (máxima).")
    due_date: date = Field(..., description="Prazo limite para o atendimento.")


class ServiceRequestRead(BaseModel):
    """Representação de uma solicitação de atendimento retornada pela API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    citizen_document: str
    service_name: str
    description: str
    impact: int
    urgency: int
    priority: RequestPriority
    due_date: date
    status: RequestStatus
    created_at: datetime
    updated_at: datetime


class StatusUpdateRequest(BaseModel):
    """Dados aceitos para alterar o status de uma solicitação."""

    new_status: RequestStatus = Field(..., description="Novo status desejado para a solicitação.")
    cancellation_reason: str | None = Field(
        default=None,
        description="Motivo do cancelamento. Obrigatório (mín. 10 caracteres) apenas quando new_status = CANCELED.",
    )


class RequestHistoryRead(BaseModel):
    """Representação de um registro de histórico retornado pela API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    request_id: int
    action: str
    previous_status: RequestStatus | None
    new_status: RequestStatus | None
    details: str | None
    created_at: datetime
