import os
import sys
from unittest.mock import patch

import pytest
from flask import Flask

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from routes import productsRoutes


@pytest.fixture
def client():
    app = Flask(__name__)
    app.register_blueprint(productsRoutes.product_bp)
    app.testing = True
    with app.test_client() as client:
        yield client


def test_update_and_delete_routes_accept_product_id(client):
    with patch("routes.productsRoutes.update_product", return_value={"mensaje": "ok"}) as update_mock, patch(
        "routes.productsRoutes.delete_product", return_value={"mensaje": "ok"}
    ) as delete_mock:
        response = client.put("/products/1", json={"name": "Laptop"})
        assert response.status_code == 200
        update_mock.assert_called_once_with(1, {"name": "Laptop"})

        response = client.delete("/products/2")
        assert response.status_code == 200
        delete_mock.assert_called_once_with(2)
