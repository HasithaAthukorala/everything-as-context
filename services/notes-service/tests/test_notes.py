import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def client():
    return TestClient(create_app(":memory:"))


def log_in(client, username):
    response = client.post(
        "/v1/sessions", json={"username": username, "password": f"{username}-demo"}
    )
    assert response.status_code == 201
    return {"Authorization": f"Bearer {response.json()['token']}"}


def test_health(client):
    assert client.get("/healthz").json() == {"status": "ok"}


def test_log_in_returns_token_and_role(client):
    response = client.post(
        "/v1/sessions", json={"username": "admin", "password": "admin-demo"}
    )
    assert response.status_code == 201
    assert response.json()["role"] == "admin"
    assert response.json()["token"]


def test_wrong_password_is_rejected(client):
    response = client.post(
        "/v1/sessions", json={"username": "member", "password": "nope"}
    )
    assert response.status_code == 401
    assert response.json() == {"error": "invalid_credentials"}


def test_notes_need_a_token(client):
    assert client.get("/v1/notes").status_code == 401
    assert client.post("/v1/notes", json={"text": "hi"}).status_code == 401


def test_member_creates_and_lists_own_notes(client):
    member = log_in(client, "member")
    created = client.post("/v1/notes", json={"text": "  first note  "}, headers=member)
    assert created.status_code == 201
    assert created.json()["text"] == "first note"
    assert created.json()["owner"] == "member"

    notes = client.get("/v1/notes", headers=member).json()["notes"]
    assert [n["text"] for n in notes] == ["first note"]


def test_empty_and_too_long_notes_are_rejected(client):
    member = log_in(client, "member")
    assert client.post("/v1/notes", json={"text": "   "}, headers=member).status_code == 400
    assert client.post("/v1/notes", json={"text": "x" * 501}, headers=member).status_code == 400


def test_member_sees_own_notes_and_admin_sees_all(client):
    member, admin = log_in(client, "member"), log_in(client, "admin")
    client.post("/v1/notes", json={"text": "from member"}, headers=member)
    client.post("/v1/notes", json={"text": "from admin"}, headers=admin)

    member_notes = client.get("/v1/notes", headers=member).json()["notes"]
    admin_notes = client.get("/v1/notes", headers=admin).json()["notes"]
    assert [n["text"] for n in member_notes] == ["from member"]
    assert [n["text"] for n in admin_notes] == ["from member", "from admin"]
