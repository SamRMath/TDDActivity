from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_sheep():
    response = client.get("/sheep/1")
    assert response.status_code == 200

    assert response.json() == {
        "id": 1,
        "name": "Spice",
        "breed": "Gotland",
        "sex": "ewe"
    }

def test_add_sheep():
    new_sheep = {
        "id": 7,
        "name": "Jane",
        "breed": "Suffolk",
        "sex": "ewe"
    }

    response = client.post("/sheep/", json=new_sheep)

    assert response.status_code == 201
    assert response.json() == new_sheep

    get_response = client.get(f"/sheep/{new_sheep['id']}")
    assert get_response.status_code == 200
    assert get_response.json() == new_sheep


def test_read_all_sheep():
    response = client.get("/sheep")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert any(sheep["name"] == "Spice" for sheep in data)
    assert any(sheep["name"] == "Blondie" for sheep in data)


def test_update_sheep():
    updated_sheep = {
        "id": 1,
        "name": "Spice Jr",
        "breed": "Gotland",
        "sex": "ewe"
    }

    response = client.put("/sheep/1", json=updated_sheep)
    assert response.status_code == 200
    assert response.json() == updated_sheep

    get_response = client.get("/sheep/1")
    assert get_response.status_code == 200
    assert get_response.json() == updated_sheep


def test_delete_sheep():
    response = client.delete("/sheep/6")
    assert response.status_code == 204

    get_response = client.get("/sheep/6")
    assert get_response.status_code == 404