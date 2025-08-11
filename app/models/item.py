from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Boolean
from app.models.base import Base

class Item(Base):
    __tablename__ = "items"
    barcode: Mapped[str] = mapped_column(String(32), primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    brand: Mapped[str | None] = mapped_column(String(128), nullable=True)
    size_label: Mapped[str | None] = mapped_column(String(64), nullable=True)
    image: Mapped[str | None] = mapped_column(String(512), nullable=True)
    quantity: Mapped[int] = mapped_column(Integer, default=1)
    department: Mapped[str] = mapped_column(String(64), default="שונות")
    purchased: Mapped[bool] = mapped_column(Boolean, default=False)

    def to_out(self):
        return {
            "barcode": self.barcode,
            "title": self.title,
            "brand": self.brand,
            "size_label": self.size_label,
            "image": self.image,
            "quantity": self.quantity,
            "department": self.department,
            "purchased": self.purchased,
        }
