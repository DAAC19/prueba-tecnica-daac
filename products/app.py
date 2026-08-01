from flask import Flask
from config import Config
from extensions import db
from routes.productsRoutes import product_bp
from routes.views import views_bp

app = Flask(__name__, template_folder="templates")

app.config.from_object(Config)
app.secret_key = "dev-secret-key"  # necesario para los mensajes flash

db.init_app(app)

app.register_blueprint(product_bp)
app.register_blueprint(views_bp)

with app.app_context():
    db.create_all()
if __name__ == "__main__":
    app.run(debug=True, port=3000)