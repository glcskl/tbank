"""Смоук-тесты API на SQLite: внешний PostgreSQL не нужен.

DATABASE_URL выставляется до импорта main, чтобы engine
инициализировался на локальном sqlite-файле.
"""
import os

os.environ["DATABASE_URL"] = "sqlite:///./test_api.db"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from main import app  # noqa: E402

DB_FILE = "./test_api.db"


@pytest.fixture(scope="session", autouse=True)
def c():
    # Вход в контекст TestClient запускает startup: init_db + сид пустой БД
    with TestClient(app) as c:
        yield c
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)


def _first_recipe_id(c: TestClient) -> int:
    recipes = c.get("/api/recipes").json()
    assert recipes, "БД должна быть засеяна рецептами"
    return recipes[0]["id"]


def test_root(c):
    r = c.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "running"


def test_health(c):
    assert c.get("/health").json()["status"] == "healthy"


def test_recipes_seeded_and_listed(c):
    data = c.get("/api/recipes").json()
    assert isinstance(data, list) and len(data) > 0
    item = data[0]
    for key in ("id", "title", "category", "cook_time", "servings"):
        assert key in item


def test_recipes_category_filter(c):
    category = c.get("/api/recipes").json()[0]["category"]
    data = c.get("/api/recipes", params={"category": category}).json()
    assert data
    assert all(r["category"] == category for r in data)


def test_recipes_search_by_title(c):
    # SQLite (тестовая БД) не понижает регистр кириллицы в LIKE,
    # поэтому зонд — слово, уже написанное в нижнем регистре
    title = c.get("/api/recipes").json()[0]["title"]
    probe = next(w for w in title.split() if w == w.lower())
    data = c.get("/api/recipes", params={"search": probe}).json()
    assert data


def test_recipe_detail_and_404(c):
    recipe_id = _first_recipe_id(c)
    r = c.get(f"/api/recipes/{recipe_id}")
    assert r.status_code == 200
    body = r.json()
    assert "ingredients" in body and "steps" in body and "reviews" in body
    assert c.get("/api/recipes/999999").status_code == 404


def test_create_review_and_validation(c):
    recipe_id = _first_recipe_id(c)
    payload = {"author": "CI", "rating": 5, "comment": "тест из pytest", "date": "25 окт 2026"}
    r = c.post(f"/api/recipes/{recipe_id}/reviews", json=payload)
    assert r.status_code == 200
    assert r.json()["rating"] == 5

    bad = {**payload, "rating": 9}
    assert c.post(f"/api/recipes/{recipe_id}/reviews", json=bad).status_code == 422
    assert c.post("/api/recipes/999999/reviews", json=payload).status_code == 404


def test_menu_plan_lifecycle(c):
    recipe_id = _first_recipe_id(c)
    day = "2030-01-01"
    payload = {
        "date": day,
        "breakfast_recipe_id": recipe_id,
        "lunch_recipe_id": recipe_id,
        "dinner_recipe_id": recipe_id,
    }
    r = c.post("/api/menu-plans", json=payload)
    assert r.status_code == 200

    plans = c.get("/api/menu-plans", params={"start_date": day, "end_date": day}).json()
    assert any(p["date"] == day for p in plans)

    r = c.delete(f"/api/menu-plans/{day}")
    assert r.status_code == 200
