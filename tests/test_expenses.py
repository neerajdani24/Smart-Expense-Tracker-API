import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.store import store


@pytest.fixture
def client():
    store.clear()
    with TestClient(app) as test_client:
        yield test_client
    store.clear()


def _sample_expense(**overrides):
    payload = {
        "title": "Lunch",
        "amount": 12.5,
        "category": "food",
        "date": "2026-08-01",
    }
    payload.update(overrides)
    return payload


def test_create_expense(client):
    response = client.post("/expenses", json=_sample_expense())
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["title"] == "Lunch"
    assert data["amount"] == 12.5
    assert data["category"] == "food"
    assert data["date"] == "2026-08-01"


def test_list_all_expenses(client):
    client.post("/expenses", json=_sample_expense(title="Coffee"))
    client.post("/expenses", json=_sample_expense(title="Bus", category="travel", amount=3.0))
    response = client.get("/expenses")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    titles = {item["title"] for item in data}
    assert titles == {"Coffee", "Bus"}


def test_filter_expenses_by_category(client):
    client.post("/expenses", json=_sample_expense(title="Pizza", category="food"))
    client.post("/expenses", json=_sample_expense(title="Taxi", category="travel", amount=20.0))
    client.post("/expenses", json=_sample_expense(title="Burger", category="Food", amount=8.0))

    response = client.get("/expenses", params={"category": "food"})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert all(item["category"].lower() == "food" for item in data)


def test_total_overall_and_by_category(client):
    client.post("/expenses", json=_sample_expense(amount=10.0, category="food"))
    client.post("/expenses", json=_sample_expense(amount=15.0, category="food", title="Dinner"))
    client.post("/expenses", json=_sample_expense(amount=5.0, category="travel", title="Metro"))

    overall = client.get("/expenses/total")
    assert overall.status_code == 200
    assert overall.json() == {"total": 30.0, "category": None}

    by_category = client.get("/expenses/total", params={"category": "food"})
    assert by_category.status_code == 200
    assert by_category.json() == {"total": 25.0, "category": "food"}


def test_delete_expense(client):
    created = client.post("/expenses", json=_sample_expense()).json()
    expense_id = created["id"]

    delete_response = client.delete(f"/expenses/{expense_id}")
    assert delete_response.status_code == 204

    list_response = client.get("/expenses")
    assert list_response.json() == []

    missing = client.delete(f"/expenses/{expense_id}")
    assert missing.status_code == 404
    assert "not found" in missing.json()["detail"].lower()


def test_invalid_payload_returns_422(client):
    negative = client.post("/expenses", json=_sample_expense(amount=-5))
    assert negative.status_code == 422

    missing_title = client.post(
        "/expenses",
        json={"amount": 10, "category": "food", "date": "2026-08-01"},
    )
    assert missing_title.status_code == 422

    bad_date = client.post("/expenses", json=_sample_expense(date="01-08-2026"))
    assert bad_date.status_code == 422
