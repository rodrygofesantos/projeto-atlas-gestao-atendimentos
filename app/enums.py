"""Enumerações de domínio do Projeto Atlas."""

from enum import Enum


class RequestStatus(str, Enum):
    """Status possíveis de uma solicitação de atendimento."""

    OPEN = "OPEN"
    IN_ANALYSIS = "IN_ANALYSIS"
    RESOLVED = "RESOLVED"
    CANCELED = "CANCELED"


class RequestPriority(str, Enum):
    """Prioridade calculada de uma solicitação de atendimento."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"
