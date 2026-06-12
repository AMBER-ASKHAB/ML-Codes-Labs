from flask import Flask, request, jsonify

app = Flask(__name__)

items = [
    {"id": 1, "name": "Laptop", "brand": "Dell","price":1000},
    {"id": 2, "name": "Monitor", "brand": "HP","price":100},
    {"id": 3, "name": "Keyboard", "brand": "Dell","price":1002},
]

@app.route('/items/search', methods=['GET'])
def search_by_brand():
    brand = request.args.get('brand')

    if not brand:
        return jsonify({"error": "Please provide brand"}), 400

    result = []
    for item in items:
        if item["brand"].lower() == brand.lower():
            result.append(item)

    return jsonify(result)

@app.route('/items/search/price', methods=['GET'])
def search_by_price():
    min_price = request.args.get('min', type=int)
    max_price = request.args.get('max', type=int)

    if min_price is None or max_price is None:
        return jsonify({"error": "Provide min and max price"}), 400

    result = []
    for item in items:
        if min_price <= item["price"] <= max_price:
            result.append(item)

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)