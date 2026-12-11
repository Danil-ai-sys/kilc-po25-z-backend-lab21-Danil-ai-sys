from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import models  # noqa: F401  (registers the tables)
from app.database import Base, engine
from app.routers import bids, live, lots, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Live auction", lifespan=lifespan)

app.include_router(users.router)
app.include_router(lots.router)
app.include_router(bids.router)
app.include_router(live.router)


@app.get("/health")
def health():
    return {"status": "ok"}
