import time
from datetime import datetime

from database import SessionLocal, engine
from models import Base, Livro
from operacoes import criar_leitor, criar_livro, devolver_livro, emprestar_livro


def hora(momento: datetime.now) -> str:
    return momento.strftime("%H:%M:%S")


def mostrar_copias(rotulo: str, livro_id: int) -> None:
    with SessionLocal() as session:
        livro = session.get(Livro, livro_id)
        print(f"{rotulo} cópias de '{livro.titulo}': {livro.copias_disponiveis}")


if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    # ETAPA 1: cadastros iniciais
    with SessionLocal() as session:
        livro1 = criar_livro(session=session, titulo="Dom Casmurro", copias_disponiveis=2)
        livro2 = criar_livro(session=session, titulo="Memórias Póstumas", copias_disponiveis=3)
        leitor1 = criar_leitor(session=session, nome="Ana", email="ana@x.com")
        leitor2 = criar_leitor(session=session, nome="Bruno", email="bruno@x.com")
        livro1_id, livro2_id = livro1.id, livro2.id
        leitor1_id, leitor2_id = leitor1.id, leitor2.id
    print("ETAPA 1: cadastros feitos")

    # ETAPA 2: novo leitor, depois de uma tentativa com e-mail repetido
    with SessionLocal() as session:
        try:
            criar_leitor(session=session, nome="Intruso", email="ana@x.com")
        except ValueError as erro:
            print("ETAPA 2: cadastro recusado ->", erro)
        carla = criar_leitor(session=session, nome="Carla", email="carla@x.com")
        print("ETAPA 2: leitora cadastrada ->", carla.nome)

    # ETAPA 3: primeiro empréstimo
    with SessionLocal() as session:
        emp1 = emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor1_id)
        print(f"ETAPA 3: emprestado às {hora(emp1.emprestado_em)} (agora são {hora(datetime.now())})")
    emp1_id = emp1.id

    time.sleep(2)

    # ETAPA 4: segundo empréstimo, 2 segundos depois
    with SessionLocal() as session:
        emp2 = emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor2_id)
        print(f"ETAPA 4: emprestado às {hora(emp2.emprestado_em)} (agora são {hora(datetime.now())})")
    mostrar_copias("ETAPA 4:", livro1_id)

    # ETAPA 5: terceiro empréstimo do mesmo livro (que só tinha 2 cópias)
    with SessionLocal() as session:
        try:
            emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor1_id)
            print("ETAPA 5: empréstimo realizado")
        except ValueError as erro:
            print("ETAPA 5: empréstimo recusado ->", erro)

    # ETAPA 6: empréstimo para o leitor número 999
    with SessionLocal() as session:
        try:
            emprestar_livro(session=session, livro_id=livro2_id, leitor_id=999)
            print("ETAPA 6: empréstimo realizado para o leitor 999")
        except ValueError as erro:
            print("ETAPA 6: empréstimo recusado ->", erro)
    mostrar_copias("ETAPA 6:", livro2_id)

    # ETAPA 7: devolução, registrada duas vezes por engano
    with SessionLocal() as session:
        devolver_livro(session=session, emprestimo_id=emp1_id)
        print("ETAPA 7: primeira devolução registrada")
    mostrar_copias("ETAPA 7:", livro1_id)

    with SessionLocal() as session:
        try:
            devolver_livro(session=session, emprestimo_id=emp1_id)
            print("ETAPA 7: segunda devolução registrada")
        except ValueError as erro:
            print("ETAPA 7: devolução recusada ->", erro)
    mostrar_copias("ETAPA 7:", livro1_id)