import os
import logging
from logging.handlers import RotatingFileHandler

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.web.routes import router as web_router
from app.media import ensure_media_dir
from app.middleware import SecurityHeadersMiddleware, AppErrorMiddleware
from app.db import SessionLocal
from app.demo_seed import init_demo_data

# Ensure data dir exists
os.makedirs(settings.data_dir, exist_ok=True)

root = logging.getLogger()
root.setLevel(logging.INFO)

fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s")

file_handler = RotatingFileHandler(settings.log_file_path, maxBytes=5 * 1024 * 1024, backupCount=5, encoding="utf-8")
file_handler.setFormatter(fmt)
file_handler.setLevel(logging.INFO)

console_handler = logging.StreamHandler()
console_handler.setFormatter(fmt)
console_handler.setLevel(logging.INFO)

if not any(isinstance(h, RotatingFileHandler) for h in root.handlers):
    root.addHandler(file_handler)
if not any(isinstance(h, logging.StreamHandler) and not isinstance(h, RotatingFileHandler) for h in root.handlers):
    root.addHandler(console_handler)

log = logging.getLogger("kb_admin")

app = FastAPI(title="SmartTherm - База знаний")

app.add_middleware(AppErrorMiddleware)
app.add_middleware(SecurityHeadersMiddleware)

ensure_media_dir()
app.mount("/media", StaticFiles(directory=settings.media_dir), name="media")

static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.isdir(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

app.include_router(web_router)


@app.on_event("startup")
def startup_tasks():
    if settings.demo_mode:
        db = SessionLocal()
        try:
            init_demo_data(db)
            log.info("DEMO_MODE enabled. Admin login=%s password=%s", "admin", "admin12345")
        finally:
            db.close()

    if (not settings.demo_mode) and settings.embed_enabled:
        try:
            from app.embeddings import encode_question_embedding
            _ = encode_question_embedding("ping")
            log.info("Embedding model warmed up successfully.")
        except Exception:
            log.exception("Embedding model warmup failed (first request may be slow).")