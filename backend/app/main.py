from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.db.init_db import init_db
from app.api.health import router as health_router
from app.api.predict import router as predict_router
from app.api.auth import router as auth_router
from app.api.historial import router as historial_router

# ============================
# App
# ============================
app = FastAPI(title="Deteccion Smog API")

# ============================
# Static uploads (backend/uploads)
# ============================
# Este archivo está en: backend/app/main.py
# parents[1] => backend/
BASE_DIR = Path(__file__).resolve().parents[1]   # .../backend
UPLOAD_DIR = BASE_DIR / "uploads"                # .../backend/uploads
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app.mount("/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads")

# ============================
# CORS (Vue)
# ============================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================
# Startup
# ============================
@app.on_event("startup")
def on_startup():
    init_db()

# ============================
# Routers
# ============================
app.include_router(health_router)
app.include_router(predict_router)
app.include_router(auth_router)
app.include_router(historial_router)
