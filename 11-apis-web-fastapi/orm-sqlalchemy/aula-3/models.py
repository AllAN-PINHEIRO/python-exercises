from datetime import datetime
from typing import Optional

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Livro(Base):
    __tablename__ = "livro"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(120), unique=True)
    copias_disponiveis: Mapped[int]


    def __repr__(self) -> str:
        return (
            f"Livro(id={self.id}, titulo={self.titulo!r}, "
            f"copias_disponiveis={self.copias_disponiveis})"
        )


class Leitor(Base):
    __tablename__ = "leitor"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)

    def __repr__(self):
        return (
            f"Leitor id={self.id}, nome {self.nome}, email {self.email})"
        )


class Emprestimo(Base):
    __tablename__ = "emprestimo"

    id: Mapped[int] = mapped_column(primary_key=True)
    livro_id: Mapped[int] = mapped_column(ForeignKey("livro.id"))
    leitor_id: Mapped[int] = mapped_column(ForeignKey("leitor.id")) #nome da tabela estava incorreta com "leitores" 
    emprestado_em: Mapped[datetime] = mapped_column(default=datetime.now) #a função estava com () no datetime.now() capturando o momento que o sistema abriu e não a hora atual
    devolvido_em: Mapped[Optional[datetime]]