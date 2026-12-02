import uuid
from fastapi.testclient import TestClient
from motion_sensor_backend.main import app
import pytest

@pytest.fixture
def recording_data():
    return {
        "activity": "walking",
        "device": "test_device",
        "sampling_frequency": 50.0,
        "readings": [
            {
                "x": 0.2,
                "y": -0.6,
                "z": 0.9,
                "timestamp": 0.0
            },
            {
                "x": 0.3,
                "y": -0.5,
                "z": 0.95,
                "timestamp": 0.02
            },
            {
                "x": 0.25,
                "y": -0.55,
                "z": 0.92,
                "timestamp": 0.04
            }
        ]
    }

client = TestClient(app)

def test_invalid_recording_id():
    response = client.get("/api/v1/motion/invalid_id")
    assert response.status_code == 422


def test_recording_not_found(monkeypatch,tmp_path):
    monkeypatch.chdir(tmp_path)
    response = client.get("/api/v1/motion/550e8400-e29b-41d4-a716-446655440000")
    assert response.status_code == 404

def test_post_readings(monkeypatch,tmp_path,recording_data):
    monkeypatch.chdir(tmp_path)
    response = client.post("/api/v1/motion",json=recording_data)
    assert response.status_code == 200
    
    res = response.json()
    recording_id = uuid.UUID(res["data"]["recording_id"])
    assert tmp_path.joinpath(f"data/raw/{recording_id}.json").exists()



def test_get_recording(monkeypatch, tmp_path, recording_data):
    monkeypatch.chdir(tmp_path)
    post_response = client.post(
        "/api/v1/motion",
        json=recording_data
    )

    assert post_response.status_code == 200
    recording_id = post_response.json()["data"]["recording_id"]
    get_response = client.get(f"/api/v1/motion/{recording_id}")
    assert get_response.status_code == 200
    retrieved_data = get_response.json()["data"]
    assert retrieved_data == recording_data


def test_invalid_activity(monkeypatch, tmp_path, recording_data):
    monkeypatch.chdir(tmp_path)
    recording_data["activity"] = "flying"

    response = client.post("/api/v1/motion", json=recording_data)

    assert response.status_code == 422


def test_empty_readings(monkeypatch, tmp_path, recording_data):
    monkeypatch.chdir(tmp_path)
    recording_data["readings"] = []

    response = client.post("/api/v1/motion", json=recording_data)

    assert response.status_code == 400

def test_zero_sampling_frequency(monkeypatch, tmp_path, recording_data):
    monkeypatch.chdir(tmp_path)
    recording_data["sampling_frequency"] = 0
    response = client.post("/api/v1/motion", json=recording_data)
    assert response.status_code == 422

def test_negative_sampling_frequency(monkeypatch, tmp_path, recording_data):
    monkeypatch.chdir(tmp_path)
    recording_data["sampling_frequency"] = -10
    response = client.post("/api/v1/motion", json=recording_data)
    assert response.status_code == 422