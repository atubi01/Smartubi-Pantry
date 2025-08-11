from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from sqlalchemy import select
from app.db.session import async_session
from app.models.kit import Kit
from app.models.item import Item
from app.services.departments import classify_department

router = APIRouter()

class KitItemOut(BaseModel):
    barcode: str
    title: str
    default_qty: int

class KitOut(BaseModel):
    id: int
    name: str
    items: List[KitItemOut]

@router.get("", response_model=List[KitOut])
async def list_kits():
    async with async_session() as session:
        res = await session.execute(select(Kit).order_by(Kit.id))
        kits = res.scalars().unique().all()
        out: List[KitOut] = []
        for k in kits:
            out.append(KitOut(
                id=k.id,
                name=k.name,
                items=[KitItemOut(barcode=li.barcode, title=li.title, default_qty=li.default_qty) for li in k.items]
            ))
        return out

@router.post("/{kit_id}/add")
async def add_kit_to_list(kit_id: int):
    async with async_session() as session:
        kit = await session.get(Kit, kit_id)
        if not kit:
            raise HTTPException(status_code=404, detail="kit not found")
        for li in kit.items:
            existing = await session.get(Item, li.barcode)
            if existing:
                existing.quantity += li.default_qty
            else:
                dep = classify_department(li.title, None)
                session.add(Item(
                    barcode=li.barcode,
                    title=li.title,
                    brand=None,
                    size_label=None,
                    image=None,
                    quantity=li.default_qty,
                    department=dep,
                    purchased=False
                ))
        await session.commit()
        return {"ok": True}
