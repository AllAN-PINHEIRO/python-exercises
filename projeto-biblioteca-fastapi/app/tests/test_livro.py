def test_criar_livro(client, heards_admin):
    resp = client.post(
        f"/livros/",
        json={  "titulo": "Memorias Póstumas",
                "copias_disponiveis": 2},
        headers= heards_admin,
     )
    assert resp.status_code == 201, resp.json()
    dados = resp.json()
    assert dados["titulo"] == "Memorias Póstumas"
    assert dados["copias_disponiveis"] == 2
    assert "id" in dados

def test_associar_livro_autor(client, heards_admin):
    resp_livro = client.post(
        f"/livros/",
        json={  "titulo": "Memorias Póstumas",
                "copias_disponiveis": 2},
        headers= heards_admin,
    )

    assert resp_livro.status_code == 201, resp_livro.json()
    livro_id = resp_livro.json()["id"]

    resp_autor = client.post(
        f"/autores/",
        json={"nome": "Machado de Assis"},
        headers= heards_admin
    )

    assert resp_autor.status_code == 201, resp_autor.json()
    autor_id = resp_autor.json()["id"]

    resp_associar = client.post(
        f"/livros/{livro_id}/autores/{autor_id}",
        headers= heards_admin
    )

    assert resp_associar.status_code == 201, resp_associar.json()
    dados = resp_associar.json()
    assert dados["id"] == livro_id
    assert len(dados["autores"]) == 1
    assert dados["autores"][0]["id"] == autor_id
    assert dados["autores"][0]["nome"] == "Machado de Assis"