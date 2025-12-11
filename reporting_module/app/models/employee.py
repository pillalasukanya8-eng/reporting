from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    department_id = Column(Integer, ForeignKey("departments.id"))
    team_id = Column(Integer, ForeignKey("teams.id"), nullable=True)   # <-- ADD THIS
