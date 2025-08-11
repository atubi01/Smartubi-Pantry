from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey
from typing import List
from app.models.base import Base

class Kit(Base):
    __tablename__ = "kits"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255))
    items: Mapped[List["KitItemLink"]] = relationship(back_populates="kit", cascade="all, delete-orphan")

class KitItemLink(Base):
    __tablename__ = "kit_items"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    kit_id: Mapped[int] = mapped_column(ForeignKey("kits.id", ondelete="CASCADE"))
    barcode: Mapped[str] = mapped_column(String(32))
    title: Mapped[str] = mapped_column(String(255))
    default_qty: Mapped[int] = mapped_column(Integer, default=1)

    kit: Mapped[Kit] = relationship(back_populates="items")
