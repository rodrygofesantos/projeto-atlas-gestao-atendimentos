"""Modelos ORM (SQLAlchemy) do Projeto Atlas."""

from datetime import date, datetime, timezone

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.enums import RequestPriority, RequestStatus


def _utc_now() -> datetime:
    """Retorna o instante atual em UTC, usado como default de colunas de data/hora."""
    return datetime.now(timezone.utc)


class ServiceRequest(Base):
    """Solicitação de atendimento prioritário registrada por um cidadão."""

    __tablename__ = "service_requests"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    citizen_document: Mapped[str] = mapped_column(String(11), nullable=False, index=True)
    service_name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    description: Mapped[str] = mapped_column(String(500), nullable=False)
    impact: Mapped[int] = mapped_column(Integer, nullable=False)
    urgency: Mapped[int] = mapped_column(Integer, nullable=False)
    priority: Mapped[RequestPriority] = mapped_column(String(20), nullable=False)
    due_date: Mapped[date] = mapped_column(Date, nullable=False)
    status: Mapped[RequestStatus] = mapped_column(
        String(20), nullable=False, default=RequestStatus.OPEN
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_utc_now, onupdate=_utc_now
    )

    history: Mapped[list["RequestHistory"]] = relationship(
        "RequestHistory",
        back_populates="request",
        cascade="all, delete-orphan",
        order_by="RequestHistory.created_at",
    )


class RequestHistory(Base):
    """Registro histórico de criação e mudanças de status de uma solicitação."""

    __tablename__ = "request_history"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    request_id: Mapped[int] = mapped_column(
        ForeignKey("service_requests.id"), nullable=False, index=True
    )
    action: Mapped[str] = mapped_column(String(50), nullable=False)
    previous_status: Mapped[RequestStatus | None] = mapped_column(String(20), nullable=True)
    new_status: Mapped[RequestStatus | None] = mapped_column(String(20), nullable=True)
    details: Mapped[str | None] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utc_now)

    request: Mapped["ServiceRequest"] = relationship("ServiceRequest", back_populates="history")
