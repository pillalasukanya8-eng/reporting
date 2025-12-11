from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from app.core.database import Base

class ProductivityRecord(Base):
    __tablename__ = "productivity_records"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    active_time = Column(Float)
    idle_time = Column(Float)
    productive_score = Column(Float)
    date = Column(DateTime)
