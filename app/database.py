"""Configuração de conexão e sessão do banco de dados SQLite."""

import os
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./data/atlas.db")

# Garante que a pasta "data" exista antes do SQLite tentar criar o arquivo.
(BASE_DIR / "data").mkdir(parents=True, exist_ok=True)

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """Classe base declarativa para os modelos ORM."""

    pass


def get_db() -> Session:
    """Fornece uma sessão de banco de dados por requisição (dependência do FastAPI)."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
