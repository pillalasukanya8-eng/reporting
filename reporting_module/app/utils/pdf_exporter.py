# app/utils/pdf_exporter.py
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from typing import Dict

def create_productivity_pdf(summary: Dict) -> BytesIO:
    """
    summary: dict with keys like employee_name, date_from, date_to, total_active_seconds, ...
    returns BytesIO with PDF content
    """
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    # Header
    c.setFont("Helvetica-Bold", 16)
    c.drawString(40, height - 50, "Productivity Report")

    c.setFont("Helvetica", 10)
    c.drawString(40, height - 70, f"Employee: {summary.get('employee_name', 'N/A')}")
    c.drawString(300, height - 70, f"Employee ID: {summary.get('employee_id', 'N/A')}")

    date_from = summary.get("date_from")
    date_to = summary.get("date_to")
    c.drawString(40, height - 90, f"Period: {date_from}  to  {date_to}")

    # Metrics
    c.setFont("Helvetica-Bold", 12)
    c.drawString(40, height - 120, "Summary Metrics")
    c.setFont("Helvetica", 10)

    total_active = summary.get("total_active_seconds", 0.0)
    total_idle = summary.get("total_idle_seconds", 0.0)
    pscore = summary.get("productivity_score", 0.0)

    c.drawString(60, height - 140, f"Total Active Time (seconds): {total_active:.2f}")
    c.drawString(60, height - 155, f"Total Idle Time (seconds): {total_idle:.2f}")
    c.drawString(60, height - 170, f"Avg Productivity Score: {pscore:.2f}")

    # Top apps (if any)
    top_apps = summary.get("top_apps", [])
    y = height - 200
    if top_apps:
        c.setFont("Helvetica-Bold", 12)
        c.drawString(40, y, "Top Applications")
        c.setFont("Helvetica", 10)
        y -= 20
        for a in top_apps:
            c.drawString(60, y, f"{a.get('name')} - {a.get('time_spent_seconds', 0)}s - {'Productive' if a.get('productive') else 'Unproductive'}")
            y -= 15

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer
