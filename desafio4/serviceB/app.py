import requests
from flask import Flask, jsonify
app = Flask(__name__)

@app.get("/info")
def info():
    r = requests.get("http://serviceA:5000/users").json()
    out = [f"{u['nome']} ativo desde 2024" for u in r]
    return jsonify(out)
