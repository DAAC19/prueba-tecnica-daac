from flask import Blueprint, request, jsonify
from controllers.productsController import *

product_bp = Blueprint("product_bp", __name__)

@product_bp.route("/api/products", methods=["GET"])
def list_products():
    return jsonify(get_all_products())

@product_bp.route("/api/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    result = get_product_by_id(product_id)
    return jsonify(result), 200

@product_bp.route("/api/products", methods=["POST"])
def add_product():
    data = request.get_json()
    result = create_product(data)
    return jsonify(result), 201

@product_bp.route("/api/products/<int:product_id>", methods=["PUT"])
def edit_product(product_id):
    data = request.get_json()
    result = update_product(product_id, data)
    return jsonify(result), 200


@product_bp.route("/api/products/<int:product_id>", methods=["DELETE"])
def remove_product(product_id):
    result = delete_product(product_id)
    return jsonify(result), 200