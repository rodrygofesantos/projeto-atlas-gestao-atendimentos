from tests.helpers import create_request, transition, valid_payload


def test_ct039_bloqueia_duplicidade_com_solicitacao_open(client):
    create_request(client, service_name="Poda de árvore")
    resp = client.post("/requests", json=valid_payload(service_name="Poda de árvore"))
    assert resp.status_code == 409


def test_ct040_bloqueia_duplicidade_com_solicitacao_in_analysis(client):
    req = create_request(client, service_name="Poda de árvore")
    transition(client, req["id"], "IN_ANALYSIS")
    resp = client.post("/requests", json=valid_payload(service_name="Poda de árvore"))
    assert resp.status_code == 409


def test_ct041_permite_nova_solicitacao_apos_resolved(client):
    req = create_request(client, service_name="Poda de árvore")
    transition(client, req["id"], "IN_ANALYSIS")
    transition(client, req["id"], "RESOLVED")
    resp = client.post("/requests", json=valid_payload(service_name="Poda de árvore"))
    assert resp.status_code == 201


def test_ct042_permite_nova_solicitacao_apos_canceled(client):
    req = create_request(client, service_name="Poda de árvore")
    transition(client, req["id"], "CANCELED", cancellation_reason="Motivo com dez.")
    resp = client.post("/requests", json=valid_payload(service_name="Poda de árvore"))
    assert resp.status_code == 201


def test_ct043_duplicidade_ignora_caixa_e_espacos_do_servico(client):
    create_request(client, service_name="Poda de árvore")
    resp = client.post("/requests", json=valid_payload(service_name="  PODA DE ÁRVORE  "))
    assert resp.status_code == 409


def test_ct044_permite_mesmo_cidadao_servicos_diferentes(client):
    create_request(client, service_name="Poda de árvore")
    resp = client.post(
        "/requests", json=valid_payload(service_name="Reparo de iluminação pública")
    )
    assert resp.status_code == 201


def test_ct045_permite_mesmo_servico_cidadaos_diferentes(client):
    create_request(client, citizen_document="12345678901", service_name="Poda de árvore")
    resp = client.post(
        "/requests",
        json=valid_payload(citizen_document="98765432100", service_name="Poda de árvore"),
    )
    assert resp.status_code == 201


def test_ct046_bloqueia_duplicidade_com_documento_normalizado(client):
    create_request(client, citizen_document="12345678901", service_name="Poda de árvore")
    resp = client.post(
        "/requests",
        json=valid_payload(citizen_document="123.456.789-01", service_name="Poda de árvore"),
    )
    assert resp.status_code == 409
