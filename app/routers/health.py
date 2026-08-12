"""Endpoint de verificação de disponibilidade da API."""

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health", summary="Verifica se a API está disponível")
def check_health() -> dict[str, str]:
    """Retorna um indicador simples de que a API está no ar."""
    return {"status": "ok"}
