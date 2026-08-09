from contextlib import asynccontextmanager
from fastapi import FastAPI

from job_scraper.db.engine import engine, Base
from job_scraper.db import models  # registers all model tables with Base.metadata

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)