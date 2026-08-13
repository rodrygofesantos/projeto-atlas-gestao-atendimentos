from tests.helpers import create_request, transition


def test_ct073_rejeita_cancelamento_sem_motivo(client):
    req = create_request(client)
    resp = transition(client, req["id"], "CANCELED")
    assert resp.status_code == 422


def test_ct074_rejeita_motivo_com_9_caracteres(client):
    req = create_request(client)
    resp = transition(client, req["id"], "CANCELED", cancellation_reason="123456789")
    assert resp.status_code == 422


def test_ct075_aceita_motivo_com_10_caracteres(client):
    req = create_request(client)
    resp = transition(client, req["id"], "CANCELED", cancellation_reason="1234567890")
    assert resp.status_code == 200


def test_ct076_rejeita_motivo_composto_apenas_por_espacos(client):
    req = create_request(client)
    resp = transition(client, req["id"], "CANCELED", cancellation_reason="            ")
    assert resp.status_code == 422


def test_ct077_armazena_motivo_no_historico(client):
    req = create_request(client)
    reason = "Cidadão solicitou o cancelamento por telefone."
    transition(client, req["id"], "CANCELED", cancellation_reason=reason)

    history = client.get(f"/requests/{req['id']}/history").json()
    assert history[-1]["action"] == "STATUS_CHANGED"
    assert history[-1]["new_status"] == "CANCELED"
    assert history[-1]["details"] == reason
