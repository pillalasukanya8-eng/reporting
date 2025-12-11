# app/schemas/reporting.py
from typing import List, Optional
from datetime import datetime, date
from pydantic import BaseModel

class AppUsageItem(BaseModel):
    name: str
    time_spent_seconds: float
    productive: bool

class WebsiteUsageItem(BaseModel):
    url: str
    time_spent_seconds: float
    productive: bool

class ProductivitySummary(BaseModel):
    employee_id: int
    employee_name: Optional[str]
    department_id: Optional[int]
    date_from: datetime
    date_to: datetime
    total_active_seconds: float
    total_idle_seconds: float
    productivity_score: float
    top_apps: List[AppUsageItem] = []
    top_websites: List[WebsiteUsageItem] = []

class DepartmentSummary(BaseModel):
    department_id: int
    department_name: Optional[str]
    date_from: datetime
    date_to: datetime
    avg_productivity_score: float
    total_active_seconds: float
    total_idle_seconds: float
    employee_count: int
