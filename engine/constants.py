"""Constants the arithmetic leans on. They are registered once, so the gate can
tell a planning constant from a measurement."""
from __future__ import annotations

from .model import Context

WEEKS_MONTH = 4.33
WORKING_DAYS_MONTH = 20


def seed(ctx: Context) -> None:
    L = ctx.ledger
    if not L.has("weeks_month"):
        L.structural("weeks_month", WEEKS_MONTH, "weeks in a month, a planning constant")
    if not L.has("working_days_month"):
        L.structural("working_days_month", WORKING_DAYS_MONTH, "working days in a month, a planning constant")
