from decimal import Decimal

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Cliente


def criar_cliente(session: Session, nome: str, email: str, idade: int) -> Cliente:
    cliente = Cliente(nome=nome, email=email, idade=idade)
    session.add(cliente)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise ValueError(f"E-mail já cadastrado: {email}")
    return cliente


def creditar_saldo(session: Session, cliente_id: int, valor: Decimal) -> Cliente:
    cliente = session.get(Cliente, cliente_id)
    if cliente is None:
        raise ValueError(f"Cliente {cliente_id} inexistente")

    cliente.saldo += valor
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
    return cliente


def transferir(session: Session, origem_id: int, destino_id: int, valor: Decimal) -> None:
    origem = session.get(Cliente, origem_id)
    destino = session.get(Cliente, destino_id)

    if origem is None:
        raise ValueError(f"Conta de origem {origem_id} inexistente")
    if destino is None:
        raise ValueError(f"Conta de destino {destino_id} inexistente")
    if origem.saldo < valor:
        raise ValueError(f"Saldo insuficiente: saldo atual {origem.saldo}, valor pedido {valor}")

    origem.saldo -= valor
    destino.saldo += valor
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise