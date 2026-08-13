import time

from tests.helpers import create_request, future_date, transition, valid_payload


def test_ct050_lista_todas_sem_filtros(client):
    a = create_request(client, service_name="Poda de árvore")
    b = create_request(client, citizen_document="98765432100", service_name="Troca de lâmpada")
    resp = client.get("/requests")
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert {a["id"], b["id"]}.issubset(ids)


def test_ct051_lista_vazia_quando_nao_ha_solicitacoes(client):
    resp = client.get("/requests")
    assert resp.status_code == 200
    assert resp.json() == []


def test_ct052_filtra_por_status(client):
    open_req = create_request(client, service_name="Serviço A")
    in_analysis_req = create_request(client, service_name="Serviço B")
    transition(client, in_analysis_req["id"], "IN_ANALYSIS")

    resp = client.get("/requests", params={"status": "OPEN"})
    assert resp.status_code == 200
    statuses = {item["status"] for item in resp.json()}
    ids = {item["id"] for item in resp.json()}
    assert statuses == {"OPEN"}
    assert open_req["id"] in ids
    assert in_analysis_req["id"] not in ids


def test_ct053_filtra_por_prioridade(client):
    critical_req = create_request(client, impact=5, urgency=5, service_name="Serviço A")
    low_req = create_request(client, impact=1, urgency=1, service_name="Serviço B")

    resp = client.get("/requests", params={"priority": "CRITICAL"})
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert critical_req["id"] in ids
    assert low_req["id"] not in ids


def test_ct054_filtra_por_documento_com_mascara(client):
    req = create_request(client, citizen_document="12345678901")
    resp = client.get("/requests", params={"citizen_document": "123.456.789-01"})
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert req["id"] in ids


def test_ct055_filtra_por_nome_servico_com_correspondencia_exata_case_insensitive(client):
    """`ilike()` é chamado sem wildcards `%`, portanto o filtro exige o valor
    completo do nome do serviço (não é uma busca parcial). A comparação
    ignora maiúsculas/minúsculas apenas para caracteres ASCII: o SQLite não
    faz "case folding" de caracteres acentuados por padrão (ver lacuna
    registrada em Docs/CASOS_DE_TESTE_FUNCIONAIS.md, seção 12, item 3)."""
    req = create_request(client, service_name="Reparo de rede eletrica")

    exact_match = client.get("/requests", params={"service_name": "REPARO DE REDE ELETRICA"})
    assert exact_match.status_code == 200
    assert req["id"] in {item["id"] for item in exact_match.json()}

    partial_match = client.get("/requests", params={"service_name": "reparo"})
    assert partial_match.status_code == 200
    assert req["id"] not in {item["id"] for item in partial_match.json()}


def test_gap03_filtro_de_servico_nao_ignora_caixa_em_caracteres_acentuados(client):
    """Documenta o risco: SQLite ILIKE não normaliza maiúsculas/minúsculas
    para caracteres acentuados por padrão, então este filtro não encontra
    a solicitação mesmo com o texto correto, exceto pela acentuação."""
    create_request(client, service_name="Poda de árvore")

    resp = client.get("/requests", params={"service_name": "PODA DE ÁRVORE"})
    assert resp.status_code == 200
    assert resp.json() == []


def test_ct056_filtra_por_intervalo_de_prazo(client):
    within = create_request(client, service_name="Serviço A", due_date=future_date(10))
    outside = create_request(client, service_name="Serviço B", due_date=future_date(200))

    resp = client.get(
        "/requests",
        params={"due_date_from": future_date(1), "due_date_to": future_date(30)},
    )
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert within["id"] in ids
    assert outside["id"] not in ids


def test_ct057_combina_multiplos_filtros(client):
    match = create_request(
        client, citizen_document="12345678901", impact=4, urgency=4, service_name="Serviço A"
    )
    create_request(
        client, citizen_document="98765432100", impact=4, urgency=4, service_name="Serviço B"
    )

    resp = client.get(
        "/requests",
        params={"status": "OPEN", "priority": "HIGH", "citizen_document": "12345678901"},
    )
    assert resp.status_code == 200
    ids = {item["id"] for item in resp.json()}
    assert ids == {match["id"]}


def test_ct058_rejeita_status_invalido_no_filtro(client):
    resp = client.get("/requests", params={"status": "INVALIDO"})
    assert resp.status_code == 422
    assert isinstance(resp.json()["detail"], list)


def test_ct059_ordena_por_prioridade_desc(client):
    low = create_request(client, impact=1, urgency=1, service_name="Serviço A")
    high = create_request(client, impact=4, urgency=4, service_name="Serviço B")
    critical = create_request(client, impact=5, urgency=5, service_name="Serviço C")
    medium = create_request(client, impact=2, urgency=2, service_name="Serviço D")

    resp = client.get("/requests")
    ids_in_order = [item["id"] for item in resp.json()]
    positions = {rid: ids_in_order.index(rid) for rid in [critical["id"], high["id"], medium["id"], low["id"]]}
    assert positions[critical["id"]] < positions[high["id"]] < positions[medium["id"]] < positions[low["id"]]


def test_ct060_ordena_por_prazo_mais_proximo_na_mesma_prioridade(client):
    later = create_request(client, impact=4, urgency=4, service_name="Serviço A", due_date=future_date(200))
    sooner = create_request(client, impact=4, urgency=4, service_name="Serviço B", due_date=future_date(5))

    resp = client.get("/requests")
    ids_in_order = [item["id"] for item in resp.json()]
    assert ids_in_order.index(sooner["id"]) < ids_in_order.index(later["id"])


def test_ct061_ordena_por_data_de_criacao_quando_prioridade_e_prazo_iguais(client):
    same_due = future_date(30)
    first = create_request(client, impact=4, urgency=4, service_name="Serviço A", due_date=same_due)
    time.sleep(0.01)
    second = create_request(client, impact=4, urgency=4, service_name="Serviço B", due_date=same_due)

    resp = client.get("/requests")
    ids_in_order = [item["id"] for item in resp.json()]
    assert ids_in_order.index(first["id"]) < ids_in_order.index(second["id"])
