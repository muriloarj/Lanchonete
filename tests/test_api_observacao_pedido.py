def test_deve_adicionar_observacao(client):
    # TODO: criar cliente

    # TODO: criar produto

    # TODO: criar pedido

    response = client.post(
        "/lanchonete/pedidos/1/observacao",
        json={
            "observacao": "Sem cebola"
        }
    )

    assert response.status_code == 200

    data = response.json()
