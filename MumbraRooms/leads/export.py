from __future__ import annotations

import datetime
from typing import Iterable

from openpyxl import Workbook


def build_leads_workbook(leads: Iterable, *, agent_phone: str | None = None) -> Workbook:
    """Create an .xlsx workbook for the provided leads."""

    wb = Workbook()
    ws = wb.active
    ws.title = "Leads"

    headers = [
        "Lead Name",
        "Mobile Number",
        "Property",
        "Message",
        "Status",
        "Created Date",
    ]
    ws.append(headers)

    for lead in leads:
        ws.append(
            [
                lead.full_name,
                lead.phone,
                getattr(getattr(lead, "listing", None), "title", ""),
                lead.message or "No message provided",
                lead.status,
                lead.created_at.date().isoformat() if getattr(lead, "created_at", None) else "",
            ]
        )

    return wb


def default_export_filename(now: datetime.date | None = None) -> str:
    if now is None:
        now = datetime.date.today()
    return f"rentnest_leads_{now:%Y_%m_%d}.xlsx"

