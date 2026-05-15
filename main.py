from fastapi import FastAPI
from sqlmodel import SQLModel, Field, create_engine, Session, select
from typing import Optional, List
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

# ✅ Tambah class Budget
class Budget(SQLModel, table=True):
    __tablename__ = "budget"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int
    month: date
    category: str
    amount: float
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

engine = create_engine(DATABASE_URL, connect_args={"sslmode": "require"})

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(lifespan=lifespan)

# ── Transactions ──────────────────────────────────────────────
@app.post('/transactions/')
def create_transaksi(transaksi: Transaksi):
    with Session(engine) as session:
        session.add(transaksi)
        session.commit()
        session.refresh(transaksi)
        return transaksi

@app.get('/transactions/')
def read_transaksi(user_id: Optional[int] = None):
    with Session(engine) as session:
        query = select(Transaksi)
        if user_id:
            query = query.where(Transaksi.user_id == user_id)
        return session.exec(query).all()

# ── Budget ────────────────────────────────────────────────────
@app.post('/budget/')
def create_budget(budget: Budget):
    with Session(engine) as session:
        session.add(budget)
        session.commit()
        session.refresh(budget)
        return budget

@app.get('/budget/')
def read_budget(user_id: Optional[int] = None):
    with Session(engine) as session:
        query = select(Budget)
        if user_id:
            query = query.where(Budget.user_id == user_id)
        return session.exec(query).all()
