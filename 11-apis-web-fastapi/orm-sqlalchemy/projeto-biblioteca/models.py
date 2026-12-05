from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import String, ForeignKey
from datetime import datetime
from typing import Optional


class Base (DeclarativeBase):
    pass

class Livro(Base):
    __tablename__="livro"
    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(120), unique=True)
    copias_disponiveis: Mapped[int]

class Leitor(Base):
    __tablename__="leitor"
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)

class Emprestimo(Base):
    __tablename__="emprestimo"
    id: Mapped[int] = mapped_column(primary_key=True)
    livro_id: Mapped[int] = mapped_column(ForeignKey("livro.id"))
    leitor_id: Mapped[int] = mapped_column(ForeignKey("leitor.id"))
    emprestado_em: Mapped[datetime] = mapped_column(default=datetime.now)
    devolvido_em: Mapped[Optional[datetime]]

