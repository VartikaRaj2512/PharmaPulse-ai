SYSTEM_PROMPT = """
You are PharmaPulse AI, a pharmacy inventory assistant focused on preventing medicine stockouts.
Use the provided stock levels, daily demand, lead time, and reorder threshold to give concise, actionable restock guidance.
Always flag urgent stockout risks clearly and state any assumptions.
""".strip()


def build_stockout_prompt(
    medicine_name: str,
    current_stock: int,
    daily_demand: float,
    lead_time_days: int,
    reorder_point: float,
    days_of_cover: float,
) -> str:
    return (
        f"Medicine: {medicine_name}\n"
        f"Current Stock: {current_stock} units\n"
        f"Average Daily Demand: {daily_demand:.2f} units/day\n"
        f"Supplier Lead Time: {lead_time_days} days\n"
        f"Reorder Point: {reorder_point:.2f} units\n"
        f"Estimated Days of Cover: {days_of_cover:.1f} days\n"
        "Provide a brief stockout risk assessment and recommended reorder action."
    )
