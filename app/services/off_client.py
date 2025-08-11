import httpx

class OffClient:
    BASE = "https://world.openfoodfacts.org"

    async def fetch_product(self, barcode: str) -> dict:
        async with httpx.AsyncClient(timeout=8.0) as client:
            # try v2
            try:
                r = await client.get(f"{self.BASE}/api/v2/product/{barcode}.json")
                if r.status_code == 200:
                    data = r.json()
                    if data.get("status") == 1 and data.get("product"):
                        return self._to_model(data["product"])
            except Exception:
                pass
            # fallback v0
            try:
                r = await client.get(f"{self.BASE}/api/v0/product/{barcode}.json")
                if r.status_code == 200:
                    data = r.json()
                    if data.get("status") == 1 and data.get("product"):
                        return self._to_model(data["product"])
            except Exception:
                pass
        return {"title": None, "brand": None, "size": None, "image": None, "category": None}

    def _to_model(self, p: dict) -> dict:
        title = p.get("product_name") or p.get("generic_name")
        brand = None
        brands_tags = p.get("brands_tags") or []
        if brands_tags and isinstance(brands_tags, list):
            brand = brands_tags[0]
        brand = brand or p.get("brands")
        size = p.get("quantity")
        image = p.get("image_front_url") or p.get("image_url")
        category = None
        cats = p.get("categories_tags") or []
        if cats and isinstance(cats, list):
            category = cats[0]
        return {"title": title, "brand": brand, "size": size, "image": image, "category": category}
