import os
import redis
from flask import Flask, jsonify

app = Flask(__name__)

cache = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=6379,
    decode_responses=True
)


@app.get("/")
def accueil():
    return jsonify(message="Bonjour DevOps")


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/visites")
def visites():
    return jsonify(visites=cache.incr("visites"))
