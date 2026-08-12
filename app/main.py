"""Ponto de entrada da aplicação FastAPI do Projeto Atlas."""

from fastapi import FastAPI

from app.database import Base, engine
from app.routers import health, requests

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Projeto Atlas - Gestão de Atendimentos",
    description=(
        "API didática para gestão de solicitações de atendimentos prioritários, "
        "criada para apoiar a análise de regras de negócio e a geração de "
        "casos de teste funcionais."
    ),
    version="1.0.0",
)

app.include_router(health.router)
app.include_router(requests.router)
