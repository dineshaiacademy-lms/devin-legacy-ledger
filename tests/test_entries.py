import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.db import Base, get_db
from app.main import app


@pytest.fixture()
def client():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)()
    app.dependency_overrides[get_db] = lambda: session
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
    session.close()
    engine.dispose()


def test_create_and_list_entry(client):
    resp = client.post(
        "/entries",
        json={
            "category": "cloud",
            "description": "CI runner credits",
            "amount_cents": 10000,
            "tax_rate": 0.18,
        },
    )
    assert resp.status_code == 201
    assert resp.json()["total_with_tax_cents"] == 11800

    listed = client.get("/entries")
    assert listed.status_code == 200
    assert len(listed.json()) == 1
