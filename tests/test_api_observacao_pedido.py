def test_deve_adicionar_observacao(client):
    response = client.post(
        "/lanchonete/pedidos/1/observacao",
        json={"observacao": "Sem cebola"}
    )

    assert response.status_code == 200
    assert response.json()["ok"] is True
    assert response.json()["mensagem"] == "Observação adicionada com sucesso"

def test_nao_deve_aceitar_observacao_vazia(client):
    response = client.post(
        "/lanchonete/pedidos/1/observacao",
        json={"observacao": ""}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Pedido não encontrado ou inválido"

def test_nao_deve_adicionar_observacao_em_pedido_finalizado(client):
    response = client.post(
        "/lanchonete/pedidos/99/observacao",
        json={"observacao": "Sem molho"}
    )

    assert response.status_code == 400

def test_deve_buscar_observacao_pedido(client):
    client.post(
        "/lanchonete/pedidos/1/observacao", 
        json={"observacao": "Entregar na mesa externa"}
    )

    response = client.get("/lanchonete/pedidos/1/observacao")

    assert response.status_code == 200
    data = response.json()
    assert data["codigo"] == 1
    assert data["observacao"] == "Entregar na mesa externa"