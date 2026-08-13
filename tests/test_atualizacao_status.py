from tests.helpers import create_request, transition


def test_ct062_open_para_in_analysis(client):
    req = create_request(client)
    resp = transition(client, req["id"], "IN_ANALYSIS")
    assert resp.status_code == 200
    assert resp.json()["status"] == "IN_ANALYSIS"


def test_ct063_open_para_canceled_com_motivo_valido(client):
    req = create_request(client)
    resp = transition(client, req["id"], "CANCELED", cancellation_reason="1234567890")
    assert resp.status_code == 200
    assert resp.json()["status"] == "CANCELED"


def test_ct064_rejeita_open_para_resolved(client):
    req = create_request(client)
    resp = transition(client, req["id"], "RESOLVED")
    assert resp.status_code == 422
    assert client.get(f"/requests/{req['id']}").json()["status"] == "OPEN"


def test_ct065_in_analysis_para_resolved(client):
    req = create_request(client)
    transition(client, req["id"], "IN_ANALYSIS")
    resp = transition(client, req["id"], "RESOLVED")
    assert resp.status_code == 200
    assert resp.json()["status"] == "RESOLVED"


def test_ct066_in_analysis_para_canceled_com_motivo_valido(client):
    req = create_request(client)
    transition(client, req["id"], "IN_ANALYSIS")
    resp = transition(
        client, req["id"], "CANCELED", cancellation_reason="Cidadão solicitou por telefone."
    )
    assert resp.status_code == 200
    assert resp.json()["status"] == "CANCELED"


def test_ct067_rejeita_in_analysis_para_open(client):
    req = create_request(client)
    transition(client, req["id"], "IN_ANALYSIS")
    resp = transition(client, req["id"], "OPEN")
    assert resp.status_code == 422


def test_ct068_rejeita_transicao_a_partir_de_resolved(client):
    req = create_request(client)
    transition(client, req["id"], "IN_ANALYSIS")
    transition(client, req["id"], "RESOLVED")
    resp = transition(client, req["id"], "CANCELED", cancellation_reason="1234567890")
    assert resp.status_code == 422


def test_ct069_rejeita_transicao_a_partir_de_canceled(client):
    req = create_request(client)
    transition(client, req["id"], "CANCELED", cancellation_reason="1234567890")
    resp = transition(client, req["id"], "IN_ANALYSIS")
    assert resp.status_code == 422


def test_ct070_rejeita_transicao_para_o_mesmo_status(client):
    req = create_request(client)
    resp = transition(client, req["id"], "OPEN")
    assert resp.status_code == 422


def test_ct071_rejeita_atualizacao_de_solicitacao_inexistente(client):
    resp = transition(client, 999999, "IN_ANALYSIS")
    assert resp.status_code == 404


def test_ct072_rejeita_new_status_fora_do_enum(client):
    req = create_request(client)
    resp = client.patch(f"/requests/{req['id']}/status", json={"new_status": "FINALIZADO"})
    assert resp.status_code == 422
    assert isinstance(resp.json()["detail"], list)
