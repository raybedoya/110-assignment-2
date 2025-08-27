from flask import Flask, request

app = Flask(__name__)


coupons = [
    {"name": "20offwithcodeA", "discount1": 0.20},
    {"name": "save30withcodeB", "discount2": 0.30}
]


products_list = [
    {"id": 1, "title": "Datejust", "category": "Datejust Mods", "price": 279.99},
    {"id": 2, "title": "Submariner", "category": "Sub Mods", "price": 279.99},
    {"id": 3, "title": "Daytona", "category": "Daytona Mods", "price": 279.99},
    {"id": 4, "title": "Explorer", "category": "Explorer Mods", "price": 279.99}
]


@app.route("/coupons", methods=["GET"])
def get_coupons():
    return (coupons)


@app.route("/coupons", methods=["POST"])
def add_coupon():
    new_coupon = request.json()
    coupons.append(new_coupon)
    return ({"message": "Coupon added successfully!", "coupon": new_coupon}),


@app.route("/coupons/<coupon_name>", methods=["GET"])
def get_coupon_by_name(coupon_name):
    for coupon in coupons:
        if coupon["name"].lower() == coupon_name.lower():
            return (coupon)
    return ({"error": "Coupon not found"}), 404


@app.route("/products/category/<category>", methods=["GET"])
def get_products_by_category(category):
    result = [p for p in products_list if p["category"].lower() == category.lower()]
    return (result)


@app.route("/products/price/<float:price>", methods=["GET"])
def get_products_by_price(price):
    result = [p for p in products_list if p["price"] < price]
    return (result)


@app.route("/products/search/<title>", methods=["GET"])
def search_product_by_title(title):
    result = [p for p in products_list if title.lower() in p["title"].lower()]
    return (result)

app.run(debug=True)