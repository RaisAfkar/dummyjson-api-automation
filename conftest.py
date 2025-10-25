import pytest
from service.auth_service import AuthService
from service.cart_service import CartService
from service.user_service import UserService
from service.product_service import ProductService
from schema.user_schema import UserSchema
from schema.cart_schema import CartSchema
from schema.auth_schema import AuthSchema
from schema.product_schema import ProductSchema
from config.config import USERNAME, PASSWORD
from validator.cart_validator import CartValidator

@pytest.fixture(scope="module")
def auth_client():
    client = AuthService()
    response = client.login(USERNAME, PASSWORD)
    assert response.status_code == 200, "Failed to authenticate user"
    return client

@pytest.fixture(scope="module")
def add_service(auth_client):
    services = {
        "auth": auth_client, 
        "cart": CartService(),
        "user": UserService(),
        "product" : ProductService()
    }

    for svc_name, svc in services.items():
        if svc_name != "auth":
            svc.set_token(auth_client.token)
            svc.set_refresh_callback(auth_client.refresh_token)

    return services

@pytest.fixture(scope="module")
def add_schema():
    return {
        "user": UserSchema(),
        "cart": CartSchema(),
        "auth": AuthSchema(),
        "product" : ProductSchema()
    }

@pytest.fixture(scope="module")
def add_validator():
    return {
        "cart" : CartValidator()
    }
