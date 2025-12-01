from flask import Flask, jsonify
app = Flask(__name__)

@app.get("/users")
def get_users():
    return jsonify([
        {"id": 1, "nome": "Patrono"},
        {"id": 2, "nome": "Ygor"}
    ])
