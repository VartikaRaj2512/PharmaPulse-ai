from dataclasses import dataclass
from src.context import InventoryContext


@dataclass
class StockoutAssessment:
    status: str
    reorder_needed: bool
    recommended_order_qty: int
    reorder_point: float
    days_of_cover: float


def evaluate_stockout(ctx: InventoryContext, target_cover_days: float = 14.0) -> StockoutAssessment:
    rp = ctx.reorder_point
    doc = ctx.days_of_cover
    reorder_needed = ctx.current_stock <= rp

    if doc <= ctx.lead_time_days:
        status = "CRITICAL"
    elif reorder_needed:
        status = "LOW_STOCK"
    else:
        status = "HEALTHY"

    if ctx.daily_demand <= 0 or not reorder_needed:
        order_qty = 0
    else:
        target_stock = ctx.daily_demand * target_cover_days
        order_qty = max(0, int(round(target_stock - ctx.current_stock)))

    return StockoutAssessment(
        status=status,
        reorder_needed=reorder_needed,
        recommended_order_qty=order_qty,
        reorder_point=rp,
        days_of_cover=doc,
    )
