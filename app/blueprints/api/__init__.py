from flask import Blueprint

api_bp = Blueprint("api", __name__)

from . import views  # noqa: E402,F401
from .v1 import v1 as v1_bp  # noqa: E402

api_bp.register_blueprint(v1_bp, url_prefix="/v1")
