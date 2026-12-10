def test_criar_emprestimo(client, heards_admin):
    resp_livro = client.post(
        f"/livros/",
        json={  "titulo": "Memorias Póstumas",
                "copias_disponiveis": 2},
        headers= heards_admin,
    )

    assert resp_livro.status_code == 201, resp_livro.json()
    livro_id = resp_livro.json()["id"]

    resp_leitor = client.post(
        f"/leitores/",
        json={"nome": "Allan",
              "email": "allan@x.com"},
        headers= heards_admin
    )

    assert resp_leitor.status_code == 201, resp_leitor.json()
    leitor_id = resp_leitor.json()["id"]


    resp_emprestimo = client.post(
        f"/emprestimos/{livro_id}/leitor/{leitor_id}",
        headers= heards_admin
    )

    assert resp_emprestimo.status_code == 201, resp_emprestimo.json()
    assert resp_emprestimo.json()["livro_id"]

def test_devolver_emprestimo(client, heards_admin, heards_leitor):
    # 1. Preparação: cria livro, leitor e realiza o empréstimo
    resp_livro = client.post(
        "/livros/",
        json={"titulo": "Dom Casmurro", "copias_disponiveis": 2},
        headers=heards_admin,
    )
    assert resp_livro.status_code == 201
    livro_id = resp_livro.json()["id"]

    resp_leitor = client.post(
        "/leitores/",
        json={"nome": "Allan", "email": "allan@x.com"},
        headers=heards_admin,
    )
    assert resp_leitor.status_code == 201
    leitor_id = resp_leitor.json()["id"]

    resp_emprestimo = client.post(
        f"/emprestimos/{livro_id}/leitor/{leitor_id}",
        headers=heards_admin,
    )
    assert resp_emprestimo.status_code == 201
    emprestimo_id = resp_emprestimo.json()["id"]

    # 2. Ação: registra a devolução via PATCH
    resp_devolucao = client.patch(
        f"/emprestimos/{emprestimo_id}",
        headers=heards_leitor,
    )

    # 3. Validação: PATCH devolve 200 OK e preenche a data de devolução
    assert resp_devolucao.status_code == 200, resp_devolucao.json()
    dados = resp_devolucao.json()
    assert dados["id"] == emprestimo_id
    assert dados["devolvido_em"] is not None

def test_listar_livros(client, heards_admin, heards_leitor):
    # 1. Preparação: cadastra um livro disponível e outro esgotado
    client.post(
        "/livros/",
        json={"titulo": "Dom Casmurro", "copias_disponiveis": 2},
        headers=heards_admin,
    )
    client.post(
        "/livros/",
        json={"titulo": "Memórias Póstumas", "copias_disponiveis": 0},
        headers=heards_admin,
    )

    # 2. Ação: consulta passando query parameters via params=
    resp = client.get(
        "/livros/",
        params={"skip": 0, "limit": 10, "apenas_disponiveis": True},
        headers=heards_leitor,
    )

    # 3. Validação: trata o retorno como lista
    assert resp.status_code == 200, resp.json()
    dados = resp.json()
    assert isinstance(dados, list)
    assert len(dados) == 1
    assert dados[0]["titulo"] == "Dom Casmurro"
