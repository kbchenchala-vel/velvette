import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


#  Helper: get JWT token
def get_token(client):
    response = client.post("/auth/login", json={
        "username": "admin",
        "password": "password"
    })
    return response.get_json()["access_token"]


#  Health check
def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


#  Auth - success
def test_login_success(client):
    response = client.post("/auth/login", json={
        "username": "admin",
        "password": "password"
    })

    data = response.get_json()

    assert response.status_code == 200
    assert "access_token" in data


#  Auth - failure
def test_login_failure(client):
    response = client.post("/auth/login", json={
        "username": "wrong",
        "password": "wrong"
    })

    assert response.status_code == 401


#  Get all products (authorized)
def test_get_products(client):
    token = get_token(client)

    response = client.get(
        "/products/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


#  Unauthorized access
def test_get_products_unauthorized(client):
    response = client.get("/products/")

    assert response.status_code == 401


#  Get single product
def test_get_product(client):
    token = get_token(client)

    response = client.get(
        "/products/1",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.get_json()["id"] == 1


#  Product not found
def test_get_product_not_found(client):
    token = get_token(client)

    response = client.get(
        "/products/999",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 404


#  Add product
def test_add_product(client):
    token = get_token(client)

    new_product = {
        "name": "Test Product",
        "price": 1234,
        "category": "Test"
    }

    response = client.post(
        "/products/",
        json=new_product,
        headers={"Authorization": f"Bearer {token}"}
    )

    data = response.get_json()

    assert response.status_code == 201
    assert data["name"] == "Test Product"


# Filter by category
def test_filter_products(client):
    token = get_token(client)

    response = client.get(
        "/products/category/Sarees",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)
