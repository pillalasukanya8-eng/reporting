# app/utils/excel_exporter.py
from io import BytesIO
import pandas as pd
from typing import List, Dict

def create_productivity_excel(rows: List[Dict], sheet_name: str = "Report") -> BytesIO:
    """
    rows: list of dicts (each dict => row)
    returns BytesIO containing xlsx file
    """
    df = pd.DataFrame(rows)
    buffer = BytesIO()
    # write
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name=sheet_name, index=False)
    buffer.seek(0)
    return buffer
