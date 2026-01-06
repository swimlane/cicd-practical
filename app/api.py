from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory "database"
items = {}

@app.route('/items', methods=['GET'])
def get_items():
    """Get all items."""
    return jsonify(items)

@app.route('/items/<string:item_id>', methods=['GET'])
def get_item(item_id):
    """Get a single item by ID."""
    item = items.get(item_id)
    if item is None:
        return jsonify({"error": "Item not found"}), 404
    return jsonify({item_id: item})

@app.route('/items', methods=['POST'])
def create_item():
    """Create a new item."""
    data = request.get_json()
    item_id = data.get('id')
    value = data.get('value')
    if not item_id or value is None:
        return jsonify({"error": "Missing 'id' or 'value'"}), 400
    if item_id in items:
        return jsonify({"error": "Item with this ID already exists"}), 409
    items[item_id] = value
    return jsonify({item_id: value}), 201

@app.route('/items/<string:item_id>', methods=['PUT'])
def update_item(item_id):
    """Update an existing item."""
    data = request.get_json()
    value = data.get('value')
    if value is None:
        return jsonify({"error": "Missing 'value'"}), 400
    if item_id not in items:
        return jsonify({"error": "Item not found"}), 404
    items[item_id] = value
    return jsonify({item_id: value})

if __name__ == '__main__':
    app.run(debug=True)
