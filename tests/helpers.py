from datetime import date, timedelta


def future_date(days: int = 90) -> str:
    return (date.today() + timedelta(days=days)).isoformat()


def today_str() -> str:
    return date.today().isoformat()


def past_date(days: int = 1) -> str:
    return (date.today() - timedelta(days=days)).isoformat()


def valid_payload(**overrides) -> dict:
    payload = {
        "citizen_document": "12345678901",
        "service_name": "Poda de árvore",
        "description": "Árvore com galhos comprometendo a rede elétrica da rua.",
        "impact": 4,
        "urgency": 5,
        "due_date": future_date(),
    }
    payload.update(overrides)
    return payload


def create_request(client, **overrides) -> dict:
    resp = client.post("/requests", json=valid_payload(**overrides))
    assert resp.status_code == 201, resp.text
    return resp.json()


def transition(client, request_id: int, new_status: str, cancellation_reason: str | None = None):
    body = {"new_status": new_status}
    if cancellation_reason is not None:
        body["cancellation_reason"] = cancellation_reason
    return client.patch(f"/requests/{request_id}/status", json=body)
