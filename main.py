
from flask import Flask, jsonify

app = Flask(__name__)

# Given room data
rooms = [
    {"id": 101, "type": "Single", "price": 1500, "available": True},
    {"id": 102, "type": "Double", "price": 2500, "available": True},
    {"id": 103, "type": "Deluxe", "price": 4000, "available": False},
    {"id": 104, "type": "Single", "price": 1800, "available": True},
    {"id": 105, "type": "Suite", "price": 6000, "available": True}
]

# 1. Hotel welcome message
@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Welcome to Hotel Management API"})

# 2. Display all rooms
@app.route('/rooms', methods=['GET'])
def get_rooms():
    return jsonify(rooms)

# 3. Display room by ID
@app.route('/rooms/<int:room_id>', methods=['GET'])
def get_room(room_id):
    for room in rooms:
        if room["id"] == room_id:
            return jsonify(room)

    return jsonify({"message": "Room not found"}), 404

# 4. Display total room count
@app.route('/room_count', methods=['GET'])
def room_count():
    return jsonify({"total_rooms": len(rooms)})

# 5. Display expensive rooms
@app.route('/expensive', methods=['GET'])
def expensive_rooms():
    result = []
    for room in rooms:
        if room["price"] > 5000:
            result.append(room)

    return jsonify(result)

# 6. Display rooms by room type
@app.route('/roomtype/<room_type>', methods=['GET'])
def get_room_type(room_type):
    result = []
    for room in rooms:
        if room["type"].lower() == room_type.lower():
            result.append(room)

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
