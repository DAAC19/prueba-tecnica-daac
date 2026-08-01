import unittest
from flask import Flask

from routes.productsRoutes import product_bp
from routes.views import views_bp


class RoutesTest(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__, template_folder="../templates")
        self.app.register_blueprint(product_bp)
        self.app.register_blueprint(views_bp)
        self.client = self.app.test_client()

    def test_api_routes_use_api_prefix(self):
        rules = list(self.app.url_map.iter_rules())
        api_rules = [rule for rule in rules if rule.rule.startswith("/api")]

        self.assertTrue(any(rule.rule == "/api/products" and "GET" in rule.methods for rule in api_rules))
        self.assertTrue(any(rule.rule == "/api/products" and "POST" in rule.methods for rule in api_rules))
        self.assertTrue(any(rule.rule == "/api/products/<int:product_id>" and "GET" in rule.methods for rule in api_rules))

    def test_view_routes_use_ui_prefixes(self):
        rules = list(self.app.url_map.iter_rules())
        view_rules = [rule for rule in rules if not rule.rule.startswith("/api")]

        self.assertTrue(any(rule.rule == "/" and rule.endpoint == "views.home" for rule in view_rules))
        self.assertTrue(any(rule.rule == "/products" and rule.endpoint == "views.products" for rule in view_rules))
        self.assertTrue(any(rule.rule == "/products/new" and rule.endpoint == "views.create" for rule in view_rules))
        self.assertTrue(any(rule.rule == "/products/<int:product_id>/edit" and rule.endpoint == "views.edit" for rule in view_rules))

    def test_home_page_renders(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_products_page_renders(self):
        response = self.client.get("/products")
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
