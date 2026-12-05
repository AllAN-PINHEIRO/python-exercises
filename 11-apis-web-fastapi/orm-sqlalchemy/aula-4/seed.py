from requests import Session

import operacoes as op


def popular_autores_e_livros(session: Session) -> None:
    # 1. Acrescenta o novo livro (ajuste o nome do parâmetro de cópias se necessário)
    op.criar_livro(session, titulo="Antologia de Contos", copias=2)

    # 2. Mapeia autores e seus livros conforme o enunciado
    dados_autores = {
        "Machado de Assis": ["Dom Casmurro", "Memórias Póstumas", "Antologia de Contos"],
        "Aluísio Azevedo": ["O Cortiço"],
        "Graciliano Ramos": ["Vidas Secas", "Antologia de Contos"],
        "Jorge Amado": ["Capitães da Areia"],
        "José de Alencar": ["Iracema"],
    }

    # 3. Cria cada autor e associa aos livros
    for nome_autor, livros in dados_autores.items():
        op.criar_autor(session, nome_autor)
        for titulo_livro in livros:
            op.associar_autor(session, titulo_livro, nome_autor)