from flask import render_template_string
from . import frontend_bp


@frontend_bp.get("/")
def index():
	return render_template_string("<h1>FK-Auth 前台</h1>")


@frontend_bp.get("/login")
def login():
	return render_template_string("<h2>登录页占位</h2>")

