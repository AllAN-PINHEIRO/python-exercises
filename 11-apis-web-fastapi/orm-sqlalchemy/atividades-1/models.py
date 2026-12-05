from sqlalchemy import ForeignKey, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session


class Base(DeclarativeBase):
    pass

class Autor(Base):
    __tablename__ = "autor"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(unique=True)
    livros: Mapped[list["Livro"]] = relationship(back_populates="autor")


class Livro(Base):
    __tablename__ = "livro"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(100))
    paginas: Mapped[int]
    autor_id: Mapped[int] = mapped_column(ForeignKey("autor.id"))
    autor: Mapped["Autor"] = relationship(back_populates="livros")


engine = create_engine("sqlite:///biblioteca_orm.db")
Base.metadata.create_all(engine)

with Session(engine) as session:
    autor = Autor(nome="teste")

    livro1 = Livro(titulo="tituloteste", paginas=202, autor=autor)
    livro2 = Livro(titulo="testedois", paginas=150, autor=autor)

    session.add(autor)
    session.commit()





print(Base.metadata.tables.keys())