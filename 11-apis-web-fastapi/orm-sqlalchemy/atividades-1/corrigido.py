from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import create_engine,Numeric
from datetime import datetime
from decimal import Decimal

class Base(DeclarativeBase):
    pass

class Cliente(Base):
    __tablename__ = "cliente"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    saldo: Mapped[Decimal] = mapped_column(Numeric(12,2), default=Decimal("0.00"))
    idade: Mapped[int]
    cadastrado_em: Mapped[datetime] = mapped_column(default=datetime.now)
