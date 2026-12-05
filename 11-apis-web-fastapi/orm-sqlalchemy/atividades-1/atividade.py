from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
from sqlalchemy import create_engine, String
from typing import Optional
from datetime import datetime

engine = create_engine("sqlite:///cliente.db", echo=True)

class Base (DeclarativeBase):
    pass

class Cliente(Base):
    __tablename__="cliente"

    id:Mapped[int] =mapped_column(primary_key=True)
    nome: Mapped[str] =mapped_column(String(100))
    email: Mapped[str] =mapped_column(String(120), unique=True)
    telefone: Mapped[Optional[str]]
    ativo: Mapped[bool] =mapped_column(default=True)
    cadastro_em: Mapped[datetime] =mapped_column(default=datetime.now)

    
    def __repr__(self) -> str:
        return f"Cliente(id={self.id}, nome={self.nome!r})"

Base.metadata.create_all(engine)
