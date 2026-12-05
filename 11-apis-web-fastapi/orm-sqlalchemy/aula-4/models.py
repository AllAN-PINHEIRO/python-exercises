from datetime import datetime
from typing import Optional

from sqlalchemy import ForeignKey, String,  Column, Table
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship




class Base(DeclarativeBase):
    pass





livro_autor = Table(
    "livro_autor",
    Base.metadata,
    Column("livro_id", ForeignKey("livro.id"), primary_key=True),
    Column("autor_id", ForeignKey("autor.id"), primary_key=True)
    
)



class Autor(Base):
    __tablename__= "autor"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome:Mapped[str] = mapped_column(String(100), unique=True)
    livros: Mapped[list["Livro"]] = relationship(secondary=livro_autor, back_populates="autores")

    def __repr__(self):
        return (
            f"id: {self.id}"
            f"autro: {self.nome},"
        )


class Livro(Base):
    __tablename__ = "livro"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(120), unique=True)
    copias_disponiveis: Mapped[int]
    emprestimos: Mapped[list["Emprestimo"]] = relationship(back_populates="livro")
    autores: Mapped[list["Autor"]] = relationship(secondary=livro_autor, back_populates="livros")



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
    emprestimos: Mapped[list["Emprestimo"]] = relationship(back_populates="leitor")



    def __repr__(self):
        return (
            f"Leitor id={self.id}, nome {self.nome}, email {self.email}"
        )
    


class Emprestimo(Base):
    __tablename__ = "emprestimo"

    id: Mapped[int] = mapped_column(primary_key=True)
    livro_id: Mapped[int] = mapped_column(ForeignKey("livro.id"))
    leitor_id: Mapped[int] = mapped_column(ForeignKey("leitor.id")) #nome da tabela estava incorreta com "leitores" 
    emprestado_em: Mapped[datetime] = mapped_column(default=datetime.now) #a função estava com () no datetime.now() capturando o momento que o sistema abriu e não a hora atual
    devolvido_em: Mapped[Optional[datetime]] = mapped_column(default=None)    
    livro: Mapped["Livro"] = relationship(back_populates="emprestimos")
    leitor: Mapped["Leitor"] = relationship(back_populates="emprestimos")

    def __repr__(self):
        return (
            f"data de emprestimo={self.emprestado_em}, para {self.leitor}"
        )

