HEARD_ADMIN = {"x-user-role": "admin"}
HEARD_LEITOR = {"x-user-role": "leitor"}


def test_criar_autor(client):
        # 2. Cadastros iniciais (perfil admin)
    resp = client.post(
        f"/autores/",
        json={"nome": "Machado de Assis"},
        headers=HEARD_ADMIN,
    )

    assert resp.status_code == 201, resp.json()
    dados = resp.json()
    assert dados["nome"] == "Machado de Assis"
    assert "id" in dados

