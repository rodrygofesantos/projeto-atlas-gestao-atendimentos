from tests.helpers import future_date, past_date, today_str, valid_payload


def test_ct002_criar_solicitacao_valida_prioridade_critical(client):
    resp = client.post("/requests", json=valid_payload(impact=4, urgency=5))
    assert resp.status_code == 201
    body = resp.json()
    assert body["priority"] == "CRITICAL"
    assert body["status"] == "OPEN"
    assert "id" in body

    get_resp = client.get(f"/requests/{body['id']}")
    assert get_resp.status_code == 200
    assert get_resp.json() == body

    history_resp = client.get(f"/requests/{body['id']}/history")
    assert history_resp.status_code == 200
    history = history_resp.json()
    assert len(history) == 1
    assert history[0]["action"] == "REQUEST_CREATED"
    assert history[0]["new_status"] == "OPEN"


def test_ct003_normaliza_documento_com_mascara(client):
    resp = client.post("/requests", json=valid_payload(citizen_document="123.456.789-01"))
    assert resp.status_code == 201
    assert resp.json()["citizen_document"] == "12345678901"


def test_ct004_rejeita_documento_com_10_digitos(client):
    resp = client.post("/requests", json=valid_payload(citizen_document="1234567890"))
    assert resp.status_code == 422
    assert isinstance(resp.json()["detail"], str)


def test_ct005_aceita_documento_com_11_digitos(client):
    resp = client.post("/requests", json=valid_payload(citizen_document="12345678901"))
    assert resp.status_code == 201


def test_ct006_rejeita_documento_com_12_digitos(client):
    resp = client.post("/requests", json=valid_payload(citizen_document="123456789012"))
    assert resp.status_code == 422


def test_ct007_rejeita_documento_vazio(client):
    resp = client.post("/requests", json=valid_payload(citizen_document=""))
    assert resp.status_code == 422
    assert isinstance(resp.json()["detail"], str)


def test_ct008_rejeita_criacao_sem_citizen_document(client):
    payload = valid_payload()
    del payload["citizen_document"]
    resp = client.post("/requests", json=payload)
    assert resp.status_code == 422
    assert isinstance(resp.json()["detail"], list)


def test_ct009_rejeita_nome_servico_vazio(client):
    resp = client.post("/requests", json=valid_payload(service_name=""))
    assert resp.status_code == 422


def test_ct010_rejeita_nome_servico_2_caracteres(client):
    resp = client.post("/requests", json=valid_payload(service_name="Po"))
    assert resp.status_code == 422


def test_ct011_aceita_nome_servico_3_caracteres(client):
    resp = client.post("/requests", json=valid_payload(service_name="Poa"))
    assert resp.status_code == 201


def test_ct012_aceita_nome_servico_100_caracteres(client):
    resp = client.post("/requests", json=valid_payload(service_name="S" * 99 + "o"))
    assert resp.status_code == 201


def test_ct013_rejeita_nome_servico_101_caracteres(client):
    resp = client.post("/requests", json=valid_payload(service_name="S" * 101))
    assert resp.status_code == 422


def test_ct014_normaliza_espacos_nome_servico(client):
    resp = client.post("/requests", json=valid_payload(service_name="  Poda de árvore  "))
    assert resp.status_code == 201
    assert resp.json()["service_name"] == "Poda de árvore"


def test_ct015_rejeita_descricao_9_caracteres(client):
    resp = client.post("/requests", json=valid_payload(description="123456789"))
    assert resp.status_code == 422


def test_ct016_aceita_descricao_10_caracteres(client):
    resp = client.post("/requests", json=valid_payload(description="1234567890"))
    assert resp.status_code == 201


def test_ct017_aceita_descricao_500_caracteres(client):
    resp = client.post("/requests", json=valid_payload(description="D" * 500))
    assert resp.status_code == 201


def test_ct018_rejeita_descricao_501_caracteres(client):
    resp = client.post("/requests", json=valid_payload(description="D" * 501))
    assert resp.status_code == 422


def test_ct019_rejeita_impacto_zero(client):
    resp = client.post("/requests", json=valid_payload(impact=0))
    assert resp.status_code == 422


def test_ct020_aceita_impacto_1(client):
    resp = client.post("/requests", json=valid_payload(impact=1, urgency=1))
    assert resp.status_code == 201


def test_ct021_aceita_impacto_5(client):
    resp = client.post("/requests", json=valid_payload(impact=5, urgency=5))
    assert resp.status_code == 201


def test_ct022_rejeita_impacto_6(client):
    resp = client.post("/requests", json=valid_payload(impact=6))
    assert resp.status_code == 422


def test_ct023_rejeita_urgencia_zero(client):
    resp = client.post("/requests", json=valid_payload(urgency=0))
    assert resp.status_code == 422


def test_ct024_rejeita_urgencia_6(client):
    resp = client.post("/requests", json=valid_payload(urgency=6))
    assert resp.status_code == 422


def test_ct025_rejeita_prazo_no_passado(client):
    resp = client.post("/requests", json=valid_payload(due_date=past_date()))
    assert resp.status_code == 422


def test_ct026_aceita_prazo_igual_a_hoje(client):
    resp = client.post("/requests", json=valid_payload(due_date=today_str()))
    assert resp.status_code == 201


def test_ct027_rejeita_due_date_formato_invalido(client):
    resp = client.post("/requests", json=valid_payload(due_date="31/12/2026"))
    assert resp.status_code == 422
    assert isinstance(resp.json()["detail"], list)


def test_ct028_status_inicial_sempre_open(client):
    resp = client.post("/requests", json=valid_payload())
    assert resp.status_code == 201
    assert resp.json()["status"] == "OPEN"


def test_ct029_ignora_priority_informado_pelo_cliente(client):
    payload = valid_payload(impact=5, urgency=5)
    payload["priority"] = "LOW"
    resp = client.post("/requests", json=payload)
    assert resp.status_code == 201
    assert resp.json()["priority"] == "CRITICAL"


def test_ct030_ignora_status_informado_pelo_cliente(client):
    payload = valid_payload()
    payload["status"] = "RESOLVED"
    resp = client.post("/requests", json=payload)
    assert resp.status_code == 201
    assert resp.json()["status"] == "OPEN"
