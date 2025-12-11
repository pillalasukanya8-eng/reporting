from sqlalchemy.orm import Session
from sqlalchemy import text
from datetime import datetime

# ---------------------------------------------------------
# Get Employee Productive Time (ACTIVE TIME SUM)
# ---------------------------------------------------------
def get_total_productive_time(db: Session, employee_id: int, start_dt: datetime, end_dt: datetime):
    query = text("""
        SELECT SUM(active_time)
        FROM productivity_records
        WHERE employee_id = :emp
          AND date BETWEEN :start_dt AND :end_dt;
    """)

    result = db.execute(query, {
        "emp": employee_id,
        "start_dt": start_dt,
        "end_dt": end_dt
    }).scalar()

    return result or 0


# ---------------------------------------------------------
# Department Summary (all employees)
# ---------------------------------------------------------
def get_department_summary(db: Session, department_id: int, start_dt: datetime, end_dt: datetime):
    query = text("""
        SELECT SUM(pr.active_time) AS total_active,
               SUM(pr.idle_time) AS total_idle,
               SUM(pr.productive_score) AS total_score
        FROM productivity_records pr
        JOIN employees e ON pr.employee_id = e.id
        WHERE e.department_id = :dept
          AND pr.date BETWEEN :start_dt AND :end_dt;
    """)

    result = db.execute(query, {
        "dept": department_id,
        "start_dt": start_dt,
        "end_dt": end_dt
    }).fetchone()

    return {
        "department_id": department_id,
        "total_active_time": result[0] or 0,
        "total_idle_time": result[1] or 0,
        "total_productive_score": result[2] or 0,
    }
