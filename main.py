from fastapi import FastAPI

from src.api.v1 import api_router

app = FastAPI(title="LootyTasker")

app.include_router(api_router, prefix="/api/v1")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
