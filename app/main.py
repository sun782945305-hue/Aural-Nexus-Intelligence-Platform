"""
Aural Nexus Intelligence Platform v4.1
--------------------------------------
Enterprise-grade multimodal visual intelligence for professional audio workflows.

The platform combines:
- DAW screenshot understanding
- waveform and spectrogram analysis
- multimodal agent suggestions
- media processing and storage management
"""

from contextlib import asynccontextmanager
import io
import logging
import os
import time

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles

from .api import auth, admin, update, image, vision, multimodal
from .core.config import ROOT_DIR
from .db.session import init_db
from .services import get_storage

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s (%(process)d) - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("AuralNexusPlatform")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing Aural Nexus database engine...")
    init_db()
    logger.info("Database initialized. Ready for multimodal validation.")

    logger.info("Initializing media storage engine...")
    storage = get_storage()
    stats = storage.get_storage_stats()
    logger.info(
        "Storage initialized: %sMB used across %s files",
        stats["total_size_mb"],
        sum(stats["file_counts"].values()),
    )

    yield

    logger.info("Aural Nexus Intelligence Platform v4.1 shutting down...")


app = FastAPI(
    title="Aural Nexus Intelligence Platform v4.1",
    description=(
        "Aural Nexus Intelligence Platform v4.1 is an enterprise-grade "
        "multimodal platform for audio workflows, visual understanding, "
        "media processing, and agent-assisted decision support.\n\n"
        "Core capabilities include DAW screenshot analysis, waveform and "
        "spectrogram understanding, multimodal suggestions, and media pipeline "
        "operations."
    ),
    version="4.1.0",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)


@app.middleware("http")
async def audit_agent_activity(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time

    logger.info(
        "Agent_Req: %s %s | Status: %s | Latency: %.4fs",
        request.method,
        request.url.path,
        response.status_code,
        process_time,
    )
    return response


@app.get("/health", tags=["System"])
def health_check():
    return {
        "status": "active",
        "service": "Aural Nexus Intelligence Platform",
        "uptime_node": os.uname().nodename if hasattr(os, "uname") else "win-host",
        "version": "4.1.0",
    }


STATIC_DIR = os.path.join(ROOT_DIR, "static")
os.makedirs(STATIC_DIR, exist_ok=True)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/admin", include_in_schema=False)
def admin_page():
    return FileResponse(
        os.path.join(ROOT_DIR, "admin.html"),
        headers={"Cache-Control": "no-cache, no-store, must-revalidate"},
    )


@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    fav = os.path.join(ROOT_DIR, "static", "favicon.ico")
    return FileResponse(fav) if os.path.exists(fav) else None


app.include_router(auth.router, prefix="/api/v2/auth", tags=["v2 - Identity"])
app.include_router(admin.router, prefix="/api/v2/admin", tags=["v2 - Governance"])
app.include_router(update.router, prefix="/api/v2/update", tags=["v2 - Asset Delivery"])

app.include_router(image.router, prefix="/api/v3/image", tags=["v3 - Image Management"])
app.include_router(vision.router, prefix="/api/v3/vision", tags=["v3 - Vision Analysis"])
app.include_router(multimodal.router, prefix="/api/v3/agent", tags=["v3 - Multimodal Agent"])


@app.get("/media/storage/stats", tags=["Media"])
async def get_media_storage_stats():
    storage = get_storage()
    return {"success": True, "data": storage.get_storage_stats()}


@app.get("/media/preview/{file_id}", tags=["Media"])
async def get_media_preview(
    file_id: str,
    subdir: str = "images",
    max_width: int = 800,
    max_height: int = 600,
):
    from PIL import Image

    storage = get_storage()
    file_data = await storage.get_file(file_id, subdir)

    if not file_data:
        return {"success": False, "error": "File not found"}

    img = Image.open(io.BytesIO(file_data))

    if img.width > max_width or img.height > max_height:
        ratio = min(max_width / img.width, max_height / img.height)
        new_size = (int(img.width * ratio), int(img.height * ratio))
        img = img.resize(new_size, Image.LANCZOS)

        buffer = io.BytesIO()
        img.save(buffer, format="PNG", optimize=True)
        buffer.seek(0)
        file_data = buffer.getvalue()

    return StreamingResponse(io.BytesIO(file_data), media_type="image/png")


logger.info("Aural Nexus Intelligence Platform v4.1 initialized successfully.")
logger.info("Vision Core: Active | Multimodal Agent: Active | Media Pipeline: Active")
