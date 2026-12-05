from dataclasses import dataclass


@dataclass
class InventoryContext:
    medicine_name: str
    current_stock: int
    daily_demand: float
    lead_time_days: int
    safety_buffer: float = 1.2

    @property
    def reorder_point(self) -> float:
        return self.daily_demand * self.lead_time_days * self.safety_buffer

    @property
    def days_of_cover(self) -> float:
        if self.daily_demand <= 0:
            return float("inf")
        return self.current_stock / self.daily_demand
