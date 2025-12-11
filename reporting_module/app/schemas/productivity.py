# app/schemas/productivity.py
from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class ProductivityRecordCreate(BaseModel):
    employee_id: int
    active_time: float  # seconds
    idle_time: float    # seconds
    productive_score: float
    date: datetime

class ProductivityRecordOut(BaseModel):
    id: int
    employee_id: int
    active_time: float
    idle_time: float
    productive_score: float
    date: datetime

    class Config:
        orm_mode = True
