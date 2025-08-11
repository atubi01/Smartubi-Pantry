from sqlalchemy import select
from app.db.session import async_session
from app.models.item import Item
from app.models.kit import Kit, KitItemLink

async def seed_data():
    async with async_session() as session:
        # items seed
        has_item = (await session.execute(select(Item))).scalars().first()
        if has_item is None:
            session.add_all([
                Item(barcode="729000001", title="חלב 3%", brand="generic", size_label="1L", image=None, quantity=1, department="חלב וביצים", purchased=False),
                Item(barcode="729000002", title="לחם פרוס", brand="generic", size_label=None, image=None, quantity=1, department="מאפיה", purchased=False),
                Item(barcode="729000003", title="ביצים L 12", brand="generic", size_label="12", image=None, quantity=1, department="חלב וביצים", purchased=False),
            ])
        # kits seed
        has_kit = (await session.execute(select(Kit))).scalars().first()
        if has_kit is None:
            base = Kit(name="מוצרי בסיס: חלב-לחם-ביצים")
            base.items = [
                KitItemLink(barcode="729000001", title="חלב 3%", default_qty=1),
                KitItemLink(barcode="729000002", title="לחם פרוס", default_qty=1),
                KitItemLink(barcode="729000003", title="ביצים L 12", default_qty=1),
            ]
            pasta = Kit(name="פסטה ורוטב")
            pasta.items = [
                KitItemLink(barcode="729000010", title="פסטה 500ג", default_qty=2),
                KitItemLink(barcode="729000011", title="רוטב עגבניות 700ג", default_qty=1),
            ]
            paper = Kit(name="נייר וטואלטיקה")
            paper.items = [
                KitItemLink(barcode="729000020", title="נייר טואלט 24 גלילים", default_qty=1),
                KitItemLink(barcode="729000021", title="מגבונים לחים", default_qty=1),
            ]
            session.add_all([base, pasta, paper])
        await session.commit()
