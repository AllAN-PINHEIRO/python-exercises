from sqlalchemy import func, select,desc
from sqlalchemy.orm import Session

from models import Emprestimo, Leitor, Livro
#não que seja obregatorio mas por boa pratica seria bom definir o tipo de retorno na função, não irei definir aqui por ser muitas funções

def livros_disponiveis(session: Session):
    return session.scalars(select(Livro).where(Livro.copias_disponiveis > 0)).all()


def buscar_leitor(session: Session, email: str):
    return session.scalars(select(Leitor).where(Leitor.email == email)).one_or_none()  # é usar .one, .one_or_none é melhor, talvez caberia aqui também um scalar ao inves de scalars


def buscar_livros(session: Session, trecho: str):
    stmt = select(Livro).where(Livro.titulo.ilike(f"%{trecho}%"))  #temos dois erros aqui, primeiro que ele não defini % para o trecho, ou seja ele espera que a str já tenha ele, o que é um erro se não foi tratado antes da chamada, seria melhor usar ilike também
    return session.scalars(stmt).all()


def livros_raros(session: Session):
    stmt = select(Livro).where(Livro.copias_disponiveis > 0, Livro.copias_disponiveis < 2)  #novamente utilizando parametros sem necessidade, o and é subentendido no select
    return session.scalars(stmt).all()


def total_de_livros(session: Session) -> int:   #observe que neste ele defini o retorno e nos demais não, demonstra uma falta de padrão
    return session.scalars(select(Livro)).all()


def pagina_de_livros(session: Session, pagina: int, tamanho: int):
    stmt = select(Livro).limit(tamanho).offset((pagina-1) * tamanho).order_by(Livro.titulo)  #tem um erro na conta aqui, pela matematica ele precisa subtrarir por 1 antes de multiplicar, nem rodei e já vi o erro aqui, talvez porque acabei de fazer o exercicio e ta fresco na mentre
    return session.scalars(stmt).all()


def emprestimos_ativos(session: Session):
    stmt = select(Emprestimo).where(Emprestimo.devolvido_em.is_(None))  #is none? quando fiz o meu fiz == none, se for usar is None melhor que seja .is_(None)
    return session.scalars(stmt).all()


def emprestimos_por_livro(session: Session):
    stmt = (
        select(Livro.titulo, func.count(Emprestimo.livro_id))  #count o que? ta vazia, vai contar o vento? hahahah
        .join(Emprestimo, Emprestimo.livro_id == Livro.id, isouter=True)  #conheço esse isouter não, coisa de doido, vou pesquisar, descobrir que é equivalente ao left join
        .group_by(Livro.id, Livro.titulo)  #se estiver seguindo a mesma regas das atividades está faltando ordenar por descrevente e o calculo do total oiu seja, faltando coisa, não vo corrigir porque já fiz na outra atividade
    )
    return session.execute(stmt).all()


def emprestimos_com_titulo(session: Session):  #erro conceitual, esse arquive deve apenas realizar consultas, por mais que o get faça apenas capturas está acessando diretamente o banco, tem formas melhores de fazer isso do que com get e laço, mas funciona
    total_emprestimos = func.count(Emprestimo.id).label("total")

    query = (select(Livro.titulo, total_emprestimos)
             .outerjoin(Emprestimo, Livro.id == Emprestimo.livro_id)
             .group_by(Livro.id, Livro.titulo)
             .order_by(desc(total_emprestimos), Livro.titulo)
             )

    return session.execute(query).all()