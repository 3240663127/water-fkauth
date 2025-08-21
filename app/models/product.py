from datetime import datetime, timedelta
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Boolean, DateTime, Integer, ForeignKey, Text
from ..extensions import db


class Product(db.Model):
	__tablename__ = "products"

	id: Mapped[int] = mapped_column(Integer, primary_key=True)
	name: Mapped[str] = mapped_column(String(200), nullable=False)
	description: Mapped[str] = mapped_column(Text, default="", nullable=False)
	is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

	skus: Mapped[list["SKU"]] = relationship("SKU", back_populates="product", cascade="all, delete-orphan")


class SKU(db.Model):
	__tablename__ = "skus"

	id: Mapped[int] = mapped_column(Integer, primary_key=True)
	product_id: Mapped[int] = mapped_column(ForeignKey("products.id"), nullable=False, index=True)
	name: Mapped[str] = mapped_column(String(200), nullable=False)
	price_cents: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
	is_card_type: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
	# 时间型：天/周/月/自定义分钟
	duration_value: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
	duration_unit: Mapped[str] = mapped_column(String(32), default="day", nullable=False)

	product: Mapped[Product] = relationship("Product", back_populates="skus")


class CardPool(db.Model):
	__tablename__ = "card_pools"

	id: Mapped[int] = mapped_column(Integer, primary_key=True)
	sku_id: Mapped[int] = mapped_column(ForeignKey("skus.id"), nullable=False, index=True)
	cipher_text: Mapped[str] = mapped_column(Text, nullable=False)
	is_used: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)


class License(db.Model):
	__tablename__ = "licenses"

	id: Mapped[int] = mapped_column(Integer, primary_key=True)
	license_key: Mapped[str] = mapped_column(String(64), unique=True, index=True, nullable=False)
	sku_id: Mapped[int] = mapped_column(ForeignKey("skus.id"), nullable=False, index=True)
	bound_device: Mapped[str | None] = mapped_column(String(128))
	bind_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
	expires_at: Mapped[datetime | None] = mapped_column(DateTime)
	is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
	created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

