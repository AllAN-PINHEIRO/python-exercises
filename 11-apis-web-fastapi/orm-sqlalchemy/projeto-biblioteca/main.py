from database import SessionLocal, engine
from models import Base, Livro
from operacoes import criar_livro, criar_leitor, emprestar_livro, devolver_livro


def mostrar_copias(rotulo: str, livro_id: int) -> None:
    with SessionLocal() as session:
        livro = session.get(Livro, livro_id)                    
        print(f"{rotulo} cópias: {livro.copias_disponiveis}")


if __name__ == "__main__":
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    # ETAPA 1: criar 1 livro (2 cópias) e 2 leitores
    with SessionLocal() as session:
        livro = criar_livro(session=session, titulo="mochileiro", copias_disponiveis=2)
        leitor1 = criar_leitor(session=session, nome="allan", email="allan@x.com")
        leitor2 = criar_leitor(session=session, nome="claud", email="claud@x.com")
        livro_id, leitor1_id, leitor2_id = livro.id, leitor1.id, leitor2.id     # ids DENTRO do with
    print("ETAPA 1: ids", livro_id,leitor1_id,leitor2_id)

    # ETAPA 2: título repetido
    with SessionLocal() as session:
        try:
            criar_livro(session=session, titulo="mochileiro", copias_disponiveis=1)
        except ValueError as erro:
            print("ETAPA 2:", erro)

    with SessionLocal() as session:
        try:
            criar_livro(session=session, titulo="teste de copia", copias_disponiveis=0)
        except ValueError as erro:
            print("ETAPA 3", erro)

    # ETAPA 3: livro com 0 cópias
    # ETAPA 4: emprestar ao leitor 1 e mostrar_copias(...)
    # ETAPA 5: emprestar para leitor 999 e mostrar_copias(...)
    # ETAPA 6: emprestar ao leitor 2 e tentar um terceiro empréstimo
    # ETAPA 7: devolver o primeiro empréstimo e mostrar_copias(...)
    # ETAPA 8: devolver o mesmo de novo e mostrar_copias(...)