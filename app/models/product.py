from sqlalchemy import String, DateTime, ForeignKey, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.database import Base
import uuid


class Product(Base):
    __tablename__ = "products"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    org_id: Mapped[str] = mapped_column(String, ForeignKey("orgs.id"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=True)
    unit: Mapped[str] = mapped_column(String(50), default="units")  # kg, pcs, meters, etc.
    par_level: Mapped[float] = mapped_column(Float, default=0)       # minimum stock threshold
    current_stock: Mapped[float] = mapped_column(Float, default=0)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    org: Mapped["Org"] = relationship("Org", back_populates="products")
    stock_logs: Mapped[list["StockLog"]] = relationship("StockLog", back_populates="product")
    orders: Mapped[list["Order"]] = relationship("Order", back_populates="product")