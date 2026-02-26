from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_singolo():
    response = client.post("/predict", json={"nome": "Mario", "eta": 30, "cliente_attivo": "SI"})
    assert response.status_code == 200
    assert isinstance(response.json(), dict)

def test_batch():
    response = client.post("/predict", json=[{"nome": "A", "eta": 20, "cliente_attivo": "NO"},{"nome": "B", "eta": 50, "cliente_attivo": "SI"}])
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_batch_over_1000():
    batch = [{"nome": f"Cliente_{i}", "eta": 30, "cliente_attivo": "SI"} for i in range(1001)]
    response = client.post("/predict", json=batch)
    assert response.status_code == 400