import os
os.environ["DATABASE_URL"] = "sqlite:///./test.db"
from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_items_flow_add_update_delete():
    r = client.get("/items")
    assert r.status_code == 200

    payload = {"barcode":"1112223334445","title":"רוטב עגבניות 700ג","quantity":1}
    r = client.post("/items", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["barcode"] == "1112223334445"

    r = client.patch("/items/1112223334445", json={"quantity":3})
    assert r.status_code == 200
    assert r.json()["quantity"] == 3

    r = client.patch("/items/1112223334445", json={"purchased":True})
    assert r.status_code == 200
    assert r.json()["purchased"] is True

    r = client.delete("/items/1112223334445")
    assert r.status_code == 200
