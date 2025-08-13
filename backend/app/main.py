from app.api.routes.document import router as documents_router
from app.config.table_config import get_session, create_db_and_tables
from fastapi import FastAPI
from contextlib import asynccontextmanager
from dotenv import load_dotenv

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(documents_router, prefix="/api", tags=["documents"])


@app.get("/")
async def root():
    return {"message": "Hello World"}
