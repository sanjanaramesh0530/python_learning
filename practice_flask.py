from flask import Flask, jsonify

app = Flask(__name__)

user_data = {
    "1": {
        "name": "Alice",
        "age": 30
    },
    "2": {
        "name": "Bob",
        "age": 25
    },
    "3": {
        "name": "Charlie",
        "age": 35
    }
}


@app.route("/")
def home():
    return "Flask API is running!"


@app.route("/get-user/<user_id>")
def get_user(user_id):
    if user_id in user_data:
        return jsonify(user_data[user_id])
    else:
        return jsonify({"error": "User not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)