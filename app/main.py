from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.items import router as items_router
from app.api.kits import router as kits_router
from app.db.session import init_db
from app.db.seed import seed_data

app = FastAPI(title="Smartubi-Pantry API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def on_startup():
    await init_db()
    await seed_data()

@app.get("/health")
async def health():
    return {"status": "ok"}

app.include_router(items_router, prefix="/items", tags=["items"])
app.include_router(kits_router, prefix="/kits", tags=["kits"])
