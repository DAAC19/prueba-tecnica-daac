from extensions import db

class Product(db.Model):
    __tablename__ = "products"
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Double, nullable=False)
    category = db.Column(db.String, nullable=False)
    stock = db.Column(db.Integer, nullable=False) 