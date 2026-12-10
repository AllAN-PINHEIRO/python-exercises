def test_criar_leitores(client, heards_admin):
    resp = client.post(
        f"/leitores/",
        json={"nome": "Allan",
              "email": "allan@x.com"},
        headers= heards_admin
    )

    assert resp.status_code == 201, resp.json()
    dados = resp.json()
    assert dados["nome"] == "Allan"
    assert "id" in dados