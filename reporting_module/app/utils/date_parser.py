from datetime import datetime
from typing import Optional

def parse_dt(value: Optional[str], default: Optional[datetime] = None):
    if value is None:
        return default

    # convert \ and / to -
    clean = value.replace("\\", "-").replace("/", "-").strip()

    formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%Y-%m-%d %H:%M",
        "%d-%m-%Y %H:%M",
        "%Y-%m-%dT%H:%M",
        "%Y-%m-%dT%H:%M:%S",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(clean, fmt)
        except:
            pass

    raise ValueError(f"Invalid date format: {value}. Allowed: YYYY-MM-DD or DD-MM-YYYY")
