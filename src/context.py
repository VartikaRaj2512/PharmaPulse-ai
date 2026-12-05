from dataclasses import dataclass
from datetime import date


def _parse_iso_date(raw: str | None) -> date | None:
    if not raw:
        return None
    try:
        return date.fromisoformat(raw.strip()[:10])
    except ValueError:
        return None


@dataclass
class InventoryContext:
    medicine_name: str
    current_stock: int
    daily_demand: float
    lead_time_days: int
    safety_buffer: float = 1.2
    stockout_flagged: bool = False
    demand_shortfall: int = 0
    dispense_status: str | None = None
    expiry_date: str | None = None
    record_date: str | None = None
    expiry_warning_days: int = 30

    @property
    def reorder_point(self) -> float:
        return self.daily_demand * self.lead_time_days * self.safety_buffer

    @property
    def days_of_cover(self) -> float:
        if self.daily_demand <= 0:
            return float("inf")
        return self.current_stock / self.daily_demand

    @property
    def is_expiry_risk(self) -> bool:
        exp = _parse_iso_date(self.expiry_date)
        if exp is None:
            return False
        ref = _parse_iso_date(self.record_date) or date.today()
        return (exp - ref).days <= self.expiry_warning_days

    @property
    def dataset_alerts(self) -> list[str]:
        alerts: list[str] = []
        if self.stockout_flagged:
            alerts.append("STOCKOUT_FLAGGED")
        if self.demand_shortfall > 0 or (
            self.dispense_status and "partial" in self.dispense_status.lower()
        ):
            alerts.append("PARTIAL_DISPENSE")
        if self.is_expiry_risk:
            alerts.append("EXPIRY_RISK")
        return alerts