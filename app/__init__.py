from flask import Flask
from .config import get_config
from .extensions import db, migrate, login_manager, jwt
from .blueprints.frontend import frontend_bp
from .blueprints.admin import admin_bp
from .blueprints.api import api_bp


def create_app(config_name: str | None = None) -> Flask:
	app = Flask(__name__, instance_relative_config=False)
	app.config.from_object(get_config(config_name))

	# 初始化扩展
	db.init_app(app)
	migrate.init_app(app, db)
	login_manager.init_app(app)
	jwt.init_app(app)

	# 导入模型，确保迁移能发现（避免循环仅在应用上下文中导入）
	with app.app_context():
		from . import models  # noqa: F401

	# 注册蓝图
	app.register_blueprint(frontend_bp)
	app.register_blueprint(admin_bp, url_prefix="/admin")
	app.register_blueprint(api_bp, url_prefix="/api")

	return app

