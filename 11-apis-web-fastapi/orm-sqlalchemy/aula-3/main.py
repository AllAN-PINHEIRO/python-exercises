import time
from datetime import datetime
import consultas
from database import SessionLocal, engine
from models import Base, Livro
from operacoes import criar_leitor, criar_livro, devolver_livro, emprestar_livro


def hora(momento: datetime.now) -> str:
    return momento.strftime("%H:%M:%S")


def mostrar_copias(rotulo: str, livro_id: int) -> None:
    with SessionLocal() as session:
        livro = session.get(Livro, livro_id)
        print(f"{rotulo} cópias de '{livro.titulo}': {livro.copias_disponiveis}")


def livros_disponiveis(session) -> list:
    livro_disponivel = consultas.listar_livros_disponiveis(session)
    return livro_disponivel

def buscar_livro(session, trecho:str) -> Livro:
    livro = consultas.buscar_livros_por_titulo(session, trecho)
    return livro

def buscar_leitor(session, email) -> Leitor:
    buscar= consultas.buscar_leitor_por_email(session, email)
    return buscar

def listar_livros(session, pagina:int, tamanho:int) -> list[Livro]:
    lista = consultas.listar_livros_pagina(session, pagina,tamanho)
    return lista

def emprestimos_ativos(session) -> int:
    emprestimos = consultas.contar_emprestimos_ativos(session)
    return emprestimos

def listar_emprestimos(session) ->list[tuple]:
    return consultas.listar_emprestimos_ativos(session)

def emprestimo_livro(session) -> list[tuple[str,int]]:
    return print(consultas.emprestimos_por_livro(session))


if __name__ == "__main__":
    with SessionLocal() as session:
        #livros_disponiveis(session)
        #buscar_livro(session,"vidas")
        #buscar_leitor(session, "bruno@x.com")
        #listar_livros(session, 2,2)
        #emprestimos_ativos(session)
        #listar_emprestimos(session)
        emprestimo_livro(session)



#abaico já foi feito a população do banco dedos, deixei aqui apenas por exercicio
"""    # ETAPA 1: cadastros iniciais
    with SessionLocal() as session:
        livro1 = criar_livro(session=session, titulo="Dom Casmurro", copias_disponiveis=3)
        livro2 = criar_livro(session=session, titulo="Memórias Póstumas", copias_disponiveis=2)
        livro3 = criar_livro(session=session, titulo="O Cortiço", copias_disponiveis=1)
        livro4 = criar_livro(session=session, titulo="Vidas Secas", copias_disponiveis=4)
        livro5 = criar_livro(session=session, titulo="Capitães da Areia", copias_disponiveis=2)
        livro6 = criar_livro(session=session, titulo="Iracema", copias_disponiveis=1)
        leitor1 = criar_leitor(session=session, nome="Ana", email="ana@x.com")
        leitor2 = criar_leitor(session=session, nome="Bruno", email="bruno@x.com")
        leitor3 = criar_leitor(session=session, nome="Carla", email="Carla@x.com")
        leitor4 = criar_leitor(session=session, nome="Diego", email="Diego@x.com")
        livro1_id, livro2_id, livro3_id, livro4_id, livro5_id,livro6_id = livro1.id, livro2.id, livro3.id, livro4.id, livro5.id, livro6.id
        leitor1_id, leitor2_id, leitor3_id, leitor4_id = leitor1.id, leitor2.id, leitor3.id, leitor4.id
    print("ETAPA 1: cadastros feitos")

    # ETAPA 3: primeiro empréstimo
    with SessionLocal() as session:
        emp1 = emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor1_id)
        emp2 = emprestar_livro(session=session, livro_id=livro3_id, leitor_id=leitor1_id)
        emp3 = emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor2_id)
        emp4 = emprestar_livro(session=session, livro_id=livro4_id, leitor_id=leitor2_id)
        emp5 = emprestar_livro(session=session, livro_id=livro1_id, leitor_id=leitor3_id)
        emp5 = emprestar_livro(session=session, livro_id=livro6_id, leitor_id=leitor3_id)
        emp5 = emprestar_livro(session=session, livro_id=livro2_id, leitor_id=leitor4_id)
        emp5 = emprestar_livro(session=session, livro_id=livro4_id, leitor_id=leitor4_id)
        print(f"ETAPA 3: emprestado às {hora(emp1.emprestado_em)} (agora são {hora(datetime.now())})")
        emp1_id = emp1.id
"""