from flask import render_template_string
from . import admin_bp


@admin_bp.get("/")
def admin_index():
	return render_template_string("<h1>FK-Auth 后台</h1>")

