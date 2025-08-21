from flask import jsonify
from . import api_bp


@api_bp.get("/health")
def health():
	return jsonify({"status": "ok"})


@api_bp.get("/v1")
def version_root():
	return jsonify({"api": "v1", "message": "FK-Auth API placeholder"})

