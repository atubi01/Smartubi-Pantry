from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from sqlalchemy import select
from app.db.session import async_session
from app.models.item import Item
from app.services.off_client import OffClient
from app.services.departments import classify_department

router = APIRouter()

class ItemIn(BaseModel):
    barcode: str
    title: Optional[str] = None
    brand: Optional[str] = None
    size_label: Optional[str] = None
    image: Optional[str] = None
    quantity: int = 1
    purchased: bool = False

class ItemUpdate(BaseModel):
    quantity: Optional[int] = None
    purchased: Optional[bool] = None

class ItemOut(BaseModel):
    barcode: str
    title: str
    brand: Optional[str]
    size_label: Optional[str]
    image: Optional[str]
    quantity: int
    department: str
    purchased: bool

@router.get("", response_model=List[ItemOut])
async def list_items():
    async with async_session() as session:
        res = await session.execute(select(Item).order_by(Item.department, Item.title))
        items = res.scalars().all()
        return [i.to_out() for i in items]

@router.post("", response_model=ItemOut)
async def add_item(item: ItemIn):
    async with async_session() as session:
        dep = classify_department(item.title or "", None)
        db_item = Item(
            barcode=item.barcode,
            title=item.title or "מוצר לא מזוהה",
            brand=item.brand,
            size_label=item.size_label,
            image=item.image,
            quantity=item.quantity,
            department=dep,
            purchased=item.purchased,
        )
        session.add(db_item)
        await session.commit()
        return db_item.to_out()

class BarcodeIn(BaseModel):
    barcode: str

@router.post("/barcode", response_model=ItemOut)
async def add_by_barcode(payload: BarcodeIn):
    code = payload.barcode.strip()
    if not code:
        raise HTTPException(status_code=400, detail="barcode missing")
    off = OffClient()
    product = await off.fetch_product(code)
    title = product.get("title") or "מוצר לא מזוהה"
    brand = product.get("brand")
    size = product.get("size")
    image = product.get("image")
    dep = classify_department(title, product.get("category"))
    async with async_session() as session:
        existing = await session.get(Item, code)
        if existing:
            existing.quantity += 1
            await session.commit()
            await session.refresh(existing)
            return existing.to_out()
        db_item = Item(
            barcode=code,
            title=title,
            brand=brand,
            size_label=size,
            image=image,
            quantity=1,
            department=dep,
            purchased=False,
        )
        session.add(db_item)
        await session.commit()
        return db_item.to_out()

@router.patch("/{barcode}", response_model=ItemOut)
async def update_item(barcode: str, patch: ItemUpdate):
    async with async_session() as session:
        item = await session.get(Item, barcode)
        if not item:
            raise HTTPException(status_code=404, detail="not found")
        if patch.quantity is not None:
            item.quantity = max(1, patch.quantity)
        if patch.purchased is not None:
            item.purchased = patch.purchased
        await session.commit()
        await session.refresh(item)
        return item.to_out()

@router.delete("/{barcode}")
async def delete_item(barcode: str):
    async with async_session() as session:
        item = await session.get(Item, barcode)
        if not item:
            raise HTTPException(status_code=404, detail="not found")
        await session.delete(item)
        await session.commit()
        return {"ok": True}
