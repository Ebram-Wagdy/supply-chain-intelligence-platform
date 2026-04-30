from sqlalchemy import String, DateTime, ForeignKey, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from app.database import Base
import uuid


class StockLog(Base):
    __tablename__ = "stock_logs"

    id: Mapped[str] = mapped_column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    product_id: Mapped[str] = mapped_column(String, ForeignKey("products.id"), nullable=False, index=True)
    quantity_change: Mapped[float] = mapped_column(Float, nullable=False)  # +/- delta
    note: Mapped[str] = mapped_column(String(500), nullable=True)
    logged_by: Mapped[str] = mapped_column(String, ForeignKey("users.id"), nullable=True)
    logged_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    product: Mapped["Product"] = relationship("Product", back_populates="stock_logs")