from datetime import datetime
from typing import Optional

from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String,Column, ForeignKey, Integer, Table

livro_autor = Table (
    "livro_autor",
    Base.metadata,
    Column("livro_id", Integer, ForeignKey("livro.id"), primary_key=True),
    Column("autor_id", Integer, ForeignKey("autor.id"), primary_key=True),
)

class Autor(Base):
    __tablename__="autor"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(100), unique=True)
    
    livro: Mapped[list["Livro"]] = relationship(secondary=livro_autor, back_populates="autores")


class Livro(Base):
    __tablename__="livro"
    id:Mapped[int] = mapped_column(primary_key=True)
    titulo:Mapped[str] = mapped_column(String(120), unique=True)
    copias_disponiveis:Mapped[int]
    emprestimo: Mapped[list["Emprestimo"]] = relationship(back_populates="livro")
    
    autores: Mapped[list["Autor"]] = relationship(secondary=livro_autor, back_populates="livro")


class Leitor(Base):
    __tablename__="leitor"
    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    emprestimo: Mapped[list["Emprestimo"]] =  relationship(back_populates="leitor")

class Emprestimo(Base):
    __tablename__="emprestimo"
    id: Mapped[int] = mapped_column(primary_key=True)
    livro_id: Mapped[int] = mapped_column(ForeignKey("livro.id"))
    leitor_id: Mapped[int] = mapped_column(ForeignKey("leitor.id"))
    emprestado_em: Mapped[datetime] = mapped_column(default=datetime.now)
    devolvido_em: Mapped[Optional[datetime]] = mapped_column(default=None)

    livro: Mapped["Livro"] =  relationship(back_populates="emprestimo")

    leitor: Mapped["Leitor"] =  relationship(back_populates="emprestimo")
