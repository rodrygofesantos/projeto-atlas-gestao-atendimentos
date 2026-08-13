from tests.helpers import create_request


def test_ct047_consulta_solicitacao_existente(client):
    req = create_request(client)
    resp = client.get(f"/requests/{req['id']}")
    assert resp.status_code == 200
    assert resp.json() == req


def test_ct048_retorna_404_para_id_inexistente(client):
    resp = client.get("/requests/999999")
    assert resp.status_code == 404
    assert isinstance(resp.json()["detail"], str)


def test_ct049_rejeita_id_em_formato_invalido(client):
    resp = client.get("/requests/abc")
    assert resp.status_code == 422
    assert isinstance(resp.json()["detail"], list)
