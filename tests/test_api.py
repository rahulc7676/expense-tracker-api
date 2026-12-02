
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    import app.database as database

    monkeypatch.setattr(
        database,
        "DATABASE",
        str(tmp_path / "test_expenses.db")
    )

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_add_expense(client):
    response = client.post(
        "/expenses",
        json={
            "description": "Food",
            "amount": 500,
            "category": "Personal"
        }
    )

    assert response.status_code == 201
    assert response.json["description"] == "Food"


def test_get_expenses(client):
    client.post(
        "/expenses",
        json={
            "description": "Travel",
            "amount": 1000
        }
    )

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json) == 1


def test_update_expense(client):
    created = client.post(
        "/expenses",
        json={"description": "Food", "amount": 500}
    )

    expense_id = created.json["id"]

    response = client.put(
        f"/expenses/{expense_id}",
        json={
            "description": "Updated Food",
            "amount": 700
        }
    )

    assert response.status_code == 200


def test_delete_expense(client):
    created = client.post(
        "/expenses",
        json={"description": "Travel", "amount": 1000}
    )

    expense_id = created.json["id"]

    response = client.delete(
        f"/expenses/{expense_id}"
    )

    assert response.status_code == 200
