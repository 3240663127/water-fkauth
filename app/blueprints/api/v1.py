from flask import Blueprint, jsonify

v1 = Blueprint("v1", __name__)


@v1.get("/ping")
def ping():
	return jsonify({"pong": True})

