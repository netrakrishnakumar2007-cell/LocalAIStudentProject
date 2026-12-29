from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import models  # noqa: F401
from app.database import Base, engine
from app.routers import ai, notes, students


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Local AI-Powered Student Management System",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(students.router)
app.include_router(ai.router)
app.include_router(notes.router)

@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status":"ok"}
