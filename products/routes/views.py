from flask import Blueprint, render_template, request, redirect, url_for, flash
from controllers.productsController import (
    get_all_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product,
)

views_bp = Blueprint("views", __name__)


@views_bp.route("/")
def home():
    return render_template("index.html")


@views_bp.route("/products")
def products():
    products = get_all_products()
    return render_template("products.html", products=products)


@views_bp.route("/products/new", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        data = {
            "name": request.form.get("name"),
            "price": float(request.form.get("price", 0)),
            "category": request.form.get("category"),
            "stock": int(request.form.get("stock", 0)),
        }
        create_product(data)
        flash("Producto creado correctamente", "success")
        return redirect(url_for("views.products"))
    return render_template("create.html")


@views_bp.route("/products/<int:product_id>/edit", methods=["GET", "POST"])
def edit(product_id):
    if request.method == "POST":
        data = {
            "name": request.form.get("name"),
            "price": float(request.form.get("price", 0)),
            "category": request.form.get("category"),
            "stock": int(request.form.get("stock", 0)),
        }
        update_product(product_id, data)
        flash("Producto actualizado correctamente", "success")
        return redirect(url_for("views.products"))

    result = get_product_by_id(product_id)
    if not isinstance(result, tuple):
        flash("Producto no encontrado", "error")
        return redirect(url_for("views.products"))

    product, status = result
    return render_template("edit.html", product=product)


@views_bp.route("/products/<int:product_id>/delete", methods=["POST"])
def delete(product_id):
    delete_product(product_id)
    flash("Producto eliminado correctamente", "success")
    return redirect(url_for("views.products"))
