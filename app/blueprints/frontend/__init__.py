from flask import Blueprint

frontend_bp = Blueprint("frontend", __name__)

from . import views  # noqa: E402,F401

