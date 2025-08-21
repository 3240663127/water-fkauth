import os


class BaseConfig:
	SECRET_KEY = os.getenv("SECRET_KEY", "dev_secret_change")
	SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///dev.db")
	SQLALCHEMY_TRACK_MODIFICATIONS = False
	JWT_SECRET_KEY = os.getenv("JWT_SECRET", "dev_jwt_change")
	SITE_NAME = os.getenv("SITE_NAME", "FK-Auth")
	SITE_BASE_URL = os.getenv("SITE_BASE_URL", "http://127.0.0.1:5000")

	LICENSE_FIRST_BIND_FREE = os.getenv("LICENSE_FIRST_BIND_FREE", "true").lower() == "true"
	LICENSE_REBIND_DEDUCT_MINUTES = int(os.getenv("LICENSE_REBIND_DEDUCT_MINUTES", "60"))
	DEFAULT_DURATION_UNIT = os.getenv("DEFAULT_DURATION_UNIT", "day")
	DEFAULT_DURATION_VALUE = int(os.getenv("DEFAULT_DURATION_VALUE", "1"))


class DevelopmentConfig(BaseConfig):
	DEBUG = True


class ProductionConfig(BaseConfig):
	DEBUG = False


def get_config(name: str | None = None):
	env = (name or os.getenv("FLASK_ENV", "development")).lower()
	if env.startswith("prod"):
		return ProductionConfig
	return DevelopmentConfig

