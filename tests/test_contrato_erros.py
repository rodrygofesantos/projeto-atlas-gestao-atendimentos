from tests.helpers import create_request, valid_payload


def test_ct085_detail_de_regras_de_negocio_e_string(client):
    create_request(client, service_name="Poda de árvore")

    duplicate = client.post("/requests", json=valid_payload(service_name="Poda de árvore"))
    assert duplicate.status_code == 409
    assert isinstance(duplicate.json()["detail"], str)

    invalid = client.post("/requests", json=valid_payload(impact=0))
    assert invalid.status_code == 422
    assert isinstance(invalid.json()["detail"], str)

    not_found = client.get("/requests/999999")
    assert not_found.status_code == 404
    assert isinstance(not_found.json()["detail"], str)


def test_ct086_detail_de_validacao_automatica_e_lista(client):
    payload = valid_payload()
    del payload["service_name"]
    resp = client.post("/requests", json=payload)
    assert resp.status_code == 422
    detail = resp.json()["detail"]
    assert isinstance(detail, list)
    assert all({"type", "loc", "msg"}.issubset(item.keys()) for item in detail)
