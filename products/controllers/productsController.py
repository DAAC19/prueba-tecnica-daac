import requests
from models.productsModel import Product
from extensions import db

def get_all_products():
    products = Product.query.order_by(Product.id.asc()).all()
    result=[]
    for product in products:
        result.append(serialize_product(product))
    return result


def get_product_by_id(product_id):
    product = Product.query.get(product_id)
    if not product:
        return{ "mensaje":"Producto no encontrado"}
    
    return serialize_product(product),200


def create_product(data):
    new_product = Product(
        name=data['name'],
        price=data['price'],
        category=data['category'],
        stock=data['stock'],
    )
    db.session.add(new_product)
    db.session.commit()
    return serialize_product(new_product),200

def update_product(product_id,data):
    product = Product.query.get(product_id)
    
    if not product:
        return{"mensaje":"Producto no encontrado"},404
    
    product.name = data.get("name", product.name)
    product.price= data.get("price", product.price)
    product.category= data.get("category", product.category)
    product.stock=data.get("stock", product.stock)
    
    db.session.commit()
    return {
        "mensaje":"Producto actualizado correctamente",
        "producto": serialize_product(product)
    },200
    
def delete_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        return{"mensaje":"Producto no encontrado"},404
    db.session.delete(product)
    return{"mensaje": "Producto eliminado exitosamente"},200
    

def serialize_product(product):
    return{
        "id":product.id,
        "name":product.name,
        "price":product.price,
        "category":product.category,
        "stock":product.stock   
    }