# app/services/ai_insights.py
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List, Dict

from app.services.reporting_service import get_employee_summary, get_department_summary

def _hours(seconds: float) -> float:
    return seconds / 3600.0

def generate_employee_insights(db: Session, employee_id: int, start: datetime, end: datetime) -> List[Dict]:
    summary = get_employee_summary(db, employee_id, start, end)
    insights = []

    active_h = _hours(summary["total_active_seconds"])
    idle_h = _hours(summary["total_idle_seconds"])
    score = summary["productivity_score"]

    # Rule 1: Low productivity score
    if score < 40:
        insights.append({
            "type": "productivity_drop",
            "message": f"Employee {employee_id} has low average productivity ({score:.1f}%). Consider review or support."
        })

    # Rule 2: High idle ratio
    total = active_h + idle_h
    if total > 0:
        idle_ratio = idle_h / total
        if idle_ratio > 0.25:
            insights.append({
                "type": "high_idle_time",
                "message": f"Idle time is {idle_ratio*100:.1f}% of total time. Consider checking task allocation or blockers."
            })

    # Rule 3: Long active hours (possible overtime)
    if active_h > 9:
        insights.append({
            "type": "long_hours",
            "message": f"Active hours are {active_h:.1f}h in the period — possible overtime or burnout risk."
        })

    return insights

def generate_department_insights(db: Session, department_id: int, start: datetime, end: datetime) -> List[Dict]:
    summary = get_department_summary(db, department_id, start, end)
    insights = []

    score = summary["avg_productivity_score"]
    emp_cnt = summary["employee_count"]

    if emp_cnt == 0:
        insights.append({
            "type": "no_data",
            "message": "No employees or data for this department in the selected period."
        })
        return insights

    # Rule 1: Department low average
    if score < 45:
        insights.append({
            "type": "dept_low_productivity",
            "message": f"Department average productivity is low ({score:.1f}%). Consider training or rebalancing."
        })

    # Rule 2: Very high variance — placeholder (would require per-employee scores)
    # Implement later if needed.

    return insights
