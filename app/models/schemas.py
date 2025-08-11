from pydantic import BaseModel
from typing import Optional, List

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

class KitItemOut(BaseModel):
    barcode: str
    title: str
    quantity: int

class KitOut(BaseModel):
    id: int
    name: str
    items: List[KitItemOut]
