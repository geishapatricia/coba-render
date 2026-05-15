from fastapi import FastAPI
from sqlmodel import SQLModel, Field, create_engine, Session
from typing import Optional
from datetime import datetime, date
from contextlib import asynccontextmanager
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

class Transaksi(SQLModel, table=True):
    __tablename__ = "transactions"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int
    description: Optional[str] = None
    amount: float
    type: str
    category: Optional[str] = None
    method: Optional[str] = None
    date: date
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

engine = create_engine(DATABASE_URL, connect_args={"sslmode": "require"})

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(lifespan=lifespan)

@app.post('/transactions/')
def create_transaksi(transaksi: Transaksi):
    with Session(engine) as session:
        session.add(transaksi)
        session.commit()
        session.refresh(transaksi)
        return transaksi

@app.get('/transactions/')
def read_transaksi():
    from sqlmodel import select
    with Session(engine) as session:
        items = session.exec(select(Transaksi)).all()
        return items
