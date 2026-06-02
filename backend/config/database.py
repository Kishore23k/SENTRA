from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from motor.motor_asyncio import AsyncIOMotorClient
from redis.asyncio import Redis
from config.settings import settings
import logging

logger = logging.getLogger(__name__)

# ─── POSTGRESQL SETUP ─────────────────────────────────────────────────────────
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    pool_size=20,
    max_overflow=0,
    pool_pre_ping=True,
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

class Base(DeclarativeBase):
    pass

async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

# ─── MONGODB SETUP ────────────────────────────────────────────────────────────
class MongoDB:
    client: AsyncIOMotorClient = None
    db = None

    @classmethod
    async def connect(cls):
        cls.client = AsyncIOMotorClient(settings.MONGO_URI)
        cls.db = cls.client[settings.MONGO_DB]
        logger.info("✅ MongoDB connected")

    @classmethod
    async def disconnect(cls):
        if cls.client:
            cls.client.close()
            logger.info("MongoDB disconnected")

    @classmethod
    def get_collection(cls, name: str):
        return cls.db[name]

# ─── REDIS SETUP ──────────────────────────────────────────────────────────────
redis_client: Redis = None

async def get_redis() -> Redis:
    global redis_client
    if redis_client is None:
        redis_client = Redis.from_url(
            settings.REDIS_URL,
            encoding="utf-8",
            decode_responses=True
        )
    return redis_client

async def init_db():
    """Create all tables on startup"""
    async with engine.begin() as conn:
        from models.postgres_models import Base as PgBase
        await conn.run_sync(PgBase.metadata.create_all)
    logger.info("✅ PostgreSQL tables created")
