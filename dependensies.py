from src.db.session import SessionLocal, AsyncSessionLocal


def get_sync_session():
    with SessionLocal() as db:
        yield db
        
async def get_async_session():
    async with AsyncSessionLocal() as db:
        yield db