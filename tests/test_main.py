from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_summary_returns_10_words():
    text = "uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece"
    response = client.post("/summaries", json={"text": text})

    assert response.status_code == 200

    data = response.json()
    summary = data["summary"]

    # Count words → must be exactly 10
    assert len(summary.split()) == 10


def test_timestamp_present():
    text = "hola mundo este es un texto de prueba con varias palabras"
    response = client.post("/summaries", json={"text": text})

    assert response.status_code == 200

    data = response.json()

    # Verify timestamp exists
    assert "timestamp" in data
    assert isinstance(data["timestamp"], str)
