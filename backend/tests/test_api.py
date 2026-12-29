from fastapi.testclient import TestClient

from sdc.api.main import app

client = TestClient(app)


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_list_breaks():
    r = client.get("/api/breaks")
    assert r.status_code == 200
    assert {b["break_id"] for b in r.json()} >= {"B-001", "B-002"}


def test_run_pauses_then_approve_completes():
    run = client.post("/api/breaks/B-001/runs").json()
    assert run["awaiting_approval"] is True
    assert run["triage"]["break_type"] == "ssi_mismatch"

    done = client.post(f"/api/runs/{run['thread_id']}/decision", json={"action": "approve"})
    assert done.status_code == 200
    assert done.json()["status"] == "completed"


def test_decision_on_finished_run_is_conflict():
    run = client.post("/api/breaks/B-001/runs").json()
    client.post(f"/api/runs/{run['thread_id']}/decision", json={"action": "reject"})
    again = client.post(f"/api/runs/{run['thread_id']}/decision", json={"action": "approve"})
    assert again.status_code == 409


def test_unknown_break_404():
    assert client.post("/api/breaks/NOPE/runs").status_code == 404
