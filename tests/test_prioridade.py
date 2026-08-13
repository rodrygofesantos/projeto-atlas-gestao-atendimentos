import pytest

from tests.helpers import valid_payload

BOUNDARIES = [
    ("CT031", 1, 1, "LOW"),
    ("CT032", 1, 2, "LOW"),
    ("CT033", 2, 2, "MEDIUM"),
    ("CT034", 3, 3, "MEDIUM"),
    ("CT035", 3, 4, "HIGH"),
    ("CT036", 4, 4, "HIGH"),
    ("CT037", 4, 5, "CRITICAL"),
    ("CT038", 5, 5, "CRITICAL"),
]


@pytest.mark.parametrize("case_id,impact,urgency,expected_priority", BOUNDARIES)
def test_calculo_de_prioridade(client, case_id, impact, urgency, expected_priority):
    resp = client.post("/requests", json=valid_payload(impact=impact, urgency=urgency))
    assert resp.status_code == 201, f"{case_id}: {resp.text}"
    assert resp.json()["priority"] == expected_priority, case_id
