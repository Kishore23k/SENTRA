from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging
from config.settings import settings
from config.database import init_db, MongoDB
from routers import employees, survey, analytics, webhooks

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Lifespan context manager for startup/shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("🚀 SENTRA Backend Starting...")
    try:
        await init_db()
        await MongoDB.connect()
        logger.info("✅ Database connections established")
    except Exception as e:
        logger.error(f"❌ Startup error: {e}")
        raise

    yield

    # Shutdown
    logger.info("🛑 SENTRA Backend Shutting Down...")
    await MongoDB.disconnect()
    logger.info("✅ Database connections closed")

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="AI-Powered Employee Health and Wellness Tracking System",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(employees.router)
app.include_router(survey.router)
app.include_router(analytics.router)
app.include_router(webhooks.router)

# ─── HEALTH & INFO ENDPOINTS ────────────────────────────────────────────────────
@app.get("/")
async def root():
    return {
        "name": settings.APP_NAME,
        "version": settings.VERSION,
        "status": "operational",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "environment": "production" if not settings.DEBUG else "development"
    }

@app.get("/config")
async def get_config():
    """Get non-sensitive configuration info"""
    return {
        "app_name": settings.APP_NAME,
        "version": settings.VERSION,
        "debug": settings.DEBUG,
        "ai_provider": "OpenAI" if settings.USE_OPENAI else "HuggingFace",
        "models": {
            "sentiment": settings.HF_MODEL_NAME,
            "emotion": settings.HF_EMOTION_MODEL,
        }
    }

# ─── ERROR HANDLERS ────────────────────────────────────────────────────────────
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
