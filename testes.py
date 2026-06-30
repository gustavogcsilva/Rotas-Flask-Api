import pytest
import requests

BASE_URL = "http://127.0.0.1:5000"
products = []

def test_create_product():
    new_product = {
        "name": "Teclado Mecânico",
        "price": 250.00
    }
    response = requests.post(f"{BASE_URL}/products", json=new_product)
    assert response.status_code == 200
    response_json =response.json()
    assert response_json["name"] == new_product["name"]
    assert response_json["price"] == new_product["price"]
    assert "id" in response_json

    products.append(response_json["id"])
