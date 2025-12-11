from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.core.database import get_db
from datetime import datetime, timedelta
import pandas as pd
import io

router = APIRouter(prefix="/reporting", tags=["Reporting & Analytics"])

# -------------------------------------------
# 1) EMPLOYEE SUMMARY
# -------------------------------------------
@router.get("/employee-summary")
def employee_summary(employee_id: int, start: datetime, end: datetime, db: Session = Depends(get_db)):
    query = text("""
        SELECT 
            SUM(active_time) AS total_active,
            SUM(idle_time) AS total_idle,
            AVG(productive_score) AS avg_score
        FROM productivity_records
        WHERE employee_id = :emp
          AND date BETWEEN :start AND :end
    """)

    result = db.execute(query, {"emp": employee_id, "start": start, "end": end}).mappings().first()
    return result


# -------------------------------------------
# 2) DEPARTMENT SUMMARY
# -------------------------------------------
@router.get("/department-summary")
def department_summary(department_id: int, start: datetime, end: datetime, db: Session = Depends(get_db)):
    query = text("""
        SELECT 
            SUM(pr.active_time) AS total_active,
            SUM(pr.idle_time) AS total_idle,
            AVG(pr.productive_score) AS avg_score
        FROM productivity_records pr
        JOIN employees e ON pr.employee_id = e.id
        WHERE e.department_id = :dept
          AND pr.date BETWEEN :start AND :end
    """)

    result = db.execute(query, {"dept": department_id, "start": start, "end": end}).mappings().first()
    return result


# -------------------------------------------
# 3) TEAM SUMMARY
# -------------------------------------------
@router.get("/team-summary")
def team_summary(team_id: int, start: datetime, end: datetime, db: Session = Depends(get_db)):
    query = text("""
        SELECT 
            SUM(pr.active_time) AS total_active,
            SUM(pr.idle_time) AS total_idle,
            AVG(pr.productive_score) AS avg_score
        FROM productivity_records pr
        JOIN employees e ON pr.employee_id = e.id
        WHERE e.team_id = :team
          AND pr.date BETWEEN :start AND :end
    """)

    result = db.execute(query, {"team": team_id, "start": start, "end": end}).mappings().first()
    return result


# -------------------------------------------
# 4) PRODUCTIVITY BY DAY
# -------------------------------------------
@router.get("/daily-report")
def daily_report(employee_id: int, db: Session = Depends(get_db)):
    query = text("""
        SELECT 
            DATE(date) AS day,
            SUM(active_time) AS active,
            SUM(idle_time) AS idle,
            AVG(productive_score) AS score
        FROM productivity_records
        WHERE employee_id = :emp
        GROUP BY DATE(date)
        ORDER BY DATE(date)
    """)
    return db.execute(query, {"emp": employee_id}).mappings().all()


# -------------------------------------------
# 5) PRODUCTIVITY BY WEEK
# -------------------------------------------
@router.get("/weekly-report")
def weekly_report(employee_id: int, db: Session = Depends(get_db)):
    query = text("""
        SELECT 
            DATE_TRUNC('week', date) AS week,
            SUM(active_time) AS active,
            SUM(idle_time) AS idle,
            AVG(productive_score) AS score
        FROM productivity_records
        WHERE employee_id = :emp
        GROUP BY DATE_TRUNC('week', date)
        ORDER BY DATE_TRUNC('week', date)
    """)
    return db.execute(query, {"emp": employee_id}).mappings().all()


# -------------------------------------------
# 6) PRODUCTIVITY BY MONTH
# -------------------------------------------
@router.get("/monthly-report")
def monthly_report(employee_id: int, db: Session = Depends(get_db)):
    query = text("""
        SELECT 
            DATE_TRUNC('month', date) AS month,
            SUM(active_time) AS active,
            SUM(idle_time) AS idle,
            AVG(productive_score) AS score
        FROM productivity_records
        WHERE employee_id = :emp
        GROUP BY DATE_TRUNC('month', date)
        ORDER BY DATE_TRUNC('month', date)
    """)
    return db.execute(query, {"emp": employee_id}).mappings().all()


# -------------------------------------------
# 7) EXPORT EXCEL
# -------------------------------------------
@router.get("/export-excel")
def export_excel(employee_id: int, db: Session = Depends(get_db)):
    query = text("""
        SELECT *
        FROM productivity_records
        WHERE employee_id = :emp
    """)
    data = db.execute(query, {"emp": employee_id}).mappings().all()

    df = pd.DataFrame(data)
    output = io.BytesIO()
    df.to_excel(output, index=False)

    return {"message": "Excel generated successfully", "rows": len(df)}


# -------------------------------------------
# 8) EXPORT PDF (Simple Text PDF)
# -------------------------------------------
@router.get("/export-pdf")
def export_pdf(employee_id: int):
    # simple response
    return {"message": "PDF export feature will be added"}


# -------------------------------------------
# 9) AI SUGGESTIONS
# -------------------------------------------
@router.get("/ai-suggestions")
def ai_suggestions(employee_id: int, db: Session = Depends(get_db)):
    query = text("""
        SELECT AVG(productive_score) AS score
        FROM productivity_records
        WHERE employee_id = :emp
    """)

    result = db.execute(query, {"emp": employee_id}).mappings().first()

    if result["score"] is None:
        return {"suggestion": "No data available."}

    score = result["score"]

    if score < 40:
        return {"suggestion": "Employee productivity is very low. Recommend workflow review."}
    elif score < 70:
        return {"suggestion": "Moderate productivity. Suggest focus time blocks."}
    else:
        return {"suggestion": "High productivity. Employee is performing well!"}
