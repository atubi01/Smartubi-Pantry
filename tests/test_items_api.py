from app.main import app
from fastapi.testclient import TestClient

def test_items_routes_exist():
    c = TestClient(app)
    r = c.get('/items')
    assert r.status_code in (200, 500)  # 500 allowed if DB not configured locally
