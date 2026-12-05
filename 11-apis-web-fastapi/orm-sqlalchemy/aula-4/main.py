import time
from datetime import datetime
import consultas
from database import SessionLocal, engine
from models import Base, Livro
import operacoes as op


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

def emprestimo_livro(session, livro_id, leitor_id) -> Emprestimo:
    emprestimo = op.emprestar_livro(session,livro_id, leitor_id)
    print(emprestimo)

def consultar_emprestimo_livros(session):
    livros = consultas.livros_com_emprestimos(session)
    
    for livro in livros:
        print(f"{livro.titulo}: {len(livro.emprestimos)}")


def emprestimos_do_leitor(session, leitor_id):
    emprestimos = consultas.listar_emprestimo_do_leitor(session, leitor_id)
        
    for titulo, emprestado_em, devolvido_em in emprestimos:
        data_emp = emprestado_em.strftime("%d/%m/%Y %H:%M")
        data_dev = devolvido_em.strftime("%d/%m/%Y %H:%M") if devolvido_em else "Em aberto"
        
        print(f"Livro: {titulo} | Emprestado em: {data_emp} | Devolução: {data_dev}")


def historico(session, leitor_id):
    historico_livro = consultas.historico_do_livro(session, leitor_id)
    for nome, emprestado_em, devolvido_em in historico_livro:
        data_emp = emprestado_em.strftime("%d/%m/%Y %H:%M")
        data_dev = devolvido_em.strftime("%d/%m/%Y %H:%M") if devolvido_em else "Em aberto"

        print(f"nome {nome}, data de emprestimo {data_emp}, devolvido em {data_dev}")

def livros_autores(session, nome_autor: str) -> None:
    livros = consultas.livros_do_autor(session, nome_autor)
    print(livros)


def listar_autores(session) -> None:
    autores = consultas.listar_autores(session)
    print(autores)

def lista_de_livros_com_autores(session) ->None:
    for livro in consultas.livros_com_autores(session):
        print(livro.titulo)
        for autor in livro.autores:
            print(" -", autor.nome)

if __name__ == "__main__":
    with SessionLocal() as session:
        #print(livros_disponiveis(session))
        #buscar_livro(session,"vidas")
        #buscar_leitor(session, "bruno@x.com")
        #print(listar_livros(session, 2,2))
        #emprestimos_ativos(session)
        #listar_emprestimos(session)
        #emprestimo_livro(session)
        #Base.metadata.create_all(engine)
        #emprestimo_livro(session, 2,1)
        #consultar_emprestimo_livros(session)
        #emprestimos_do_leitor(session, 2)
        #historico(session, 4)
        #livros_autores(session, "Machado de Assis")
        #listar_autores(session)
        lista_de_livros_com_autores(session)
