from decimal import Decimal

from database import SessionLocal, engine
from models import Base, Cliente
from operacoes import criar_cliente, creditar_saldo, transferir


def mostrar_saldos(rotulo: str, ana_id: int, bia_id: int) -> None:
    with SessionLocal() as session:
        ana = session.get(Cliente, ana_id)
        bia = session.get(Cliente, bia_id)
        print(f"{rotulo} Ana: {ana.saldo} | Bia: {bia.saldo}")


if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    # ETAPA 1: criar Ana e Bia (ids guardados DENTRO do with)
    with SessionLocal() as session:
        ana = criar_cliente(session=session, nome="Ana", email="ana@x.com", idade=22)
        bia = criar_cliente(session=session, nome="Bia", email="bia@x.com", idade=20)
        ana_id, bia_id = ana.id, bia.id
    print("ETAPA 1: ids", ana_id, bia_id)

    # ETAPA 2: e-mail duplicado
    with SessionLocal() as session:
        try:
            criar_cliente(session=session, nome="Dudu", email="ana@x.com", idade=23)
        except ValueError as erro:
            print("ETAPA 2:", erro)

    # ETAPA 3: creditar
    with SessionLocal() as session:
        cliente = creditar_saldo(session=session, cliente_id=ana_id, valor=Decimal("100.00"))
        print("ETAPA 3: saldo da Ana", cliente.saldo)

    # ETAPA 4: transferência que funciona
    with SessionLocal() as session:
        transferir(session=session, origem_id=ana_id, destino_id=bia_id, valor=Decimal("30.00"))
    mostrar_saldos("ETAPA 4:", ana_id, bia_id)

    # ETAPA 5: transferência que deve falhar
    print("ETAPA 5: tentando transferir 500...")
    with SessionLocal() as session:
        try:
            transferir(session=session, origem_id=ana_id, destino_id=bia_id, valor=Decimal("500.00"))
        except ValueError as erro:
            print("ETAPA 5: recusada ->", erro)

    # ETAPA 6: a prova, numa sessão nova
    mostrar_saldos("ETAPA 6:", ana_id, bia_id)