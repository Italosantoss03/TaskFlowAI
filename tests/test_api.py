import pytest
from app import create_app


@pytest.fixture
def client():
    app = create_app({"SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:", "TESTING": True})
    return app.test_client()


def test_health(client):
    assert client.get("/api/health").json["status"] == "ok"


def test_task_autoclassified(client):
    r = client.post("/api/tasks", json={"title": "Corrigir bug grave que impede o login"})
    assert r.status_code == 201 and r.json["priority"] == "alta"


def test_validation(client):
    assert client.post("/api/tasks", json={}).status_code == 400
    assert client.post("/api/members", json={"name": ""}).status_code == 400


def test_full_flow_optimize(client):
    for n in ("Ana", "Bruno"):
        client.post("/api/members", json={"name": n})
    for i, h in enumerate([5, 3, 8, 2, 6]):
        client.post("/api/tasks", json={"title": f"tarefa {i}", "hours": h})
    r = client.post("/api/optimize", json={})
    assert r.status_code == 200 and r.json["imbalance"] <= 2
    assert all(t["assignee_id"] for t in client.get("/api/tasks").json)


def test_optimize_without_members(client):
    assert client.post("/api/optimize", json={}).status_code == 400
