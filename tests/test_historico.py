from tests.helpers import create_request, transition


def test_ct078_historico_inicial_com_um_registro(client):
    req = create_request(client)
    history = client.get(f"/requests/{req['id']}/history").json()
    assert len(history) == 1
    assert history[0]["action"] == "REQUEST_CREATED"
    assert history[0]["previous_status"] is None
    assert history[0]["new_status"] == "OPEN"


def test_ct079_historico_em_ordem_cronologica_apos_transicao(client):
    req = create_request(client)
    transition(client, req["id"], "IN_ANALYSIS")

    history = client.get(f"/requests/{req['id']}/history").json()
    assert len(history) == 2
    assert history[0]["action"] == "REQUEST_CREATED"
    assert history[1]["action"] == "STATUS_CHANGED"
    assert history[0]["created_at"] <= history[1]["created_at"]


def test_ct080_rejeita_historico_de_solicitacao_inexistente(client):
    resp = client.get("/requests/999999/history")
    assert resp.status_code == 404


def test_ct081_nenhum_registro_apos_transicao_rejeitada(client):
    req = create_request(client)
    history_before = client.get(f"/requests/{req['id']}/history").json()

    resp = transition(client, req["id"], "RESOLVED")
    assert resp.status_code == 422

    history_after = client.get(f"/requests/{req['id']}/history").json()
    assert len(history_after) == len(history_before)
