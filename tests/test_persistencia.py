from tests.helpers import create_request, transition


def test_ct082_solicitacao_recuperavel_em_nova_consulta(client):
    req = create_request(client)
    resp = client.get(f"/requests/{req['id']}")
    assert resp.status_code == 200
    assert resp.json() == req


def test_ct083_status_persistido_apos_transicao(client):
    req = create_request(client)
    transition(client, req["id"], "IN_ANALYSIS")

    resp = client.get(f"/requests/{req['id']}")
    assert resp.json()["status"] == "IN_ANALYSIS"


def test_ct084_updated_at_muda_apos_transicao(client):
    req = create_request(client)
    initial_updated_at = req["updated_at"]

    resp = transition(client, req["id"], "IN_ANALYSIS")

    assert resp.json()["updated_at"] > initial_updated_at
