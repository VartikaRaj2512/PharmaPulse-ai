import os
from src.context import InventoryContext
from src.prompts import SYSTEM_PROMPT, build_stockout_prompt
from src.stockout import evaluate_stockout


def prepare_restock_brief(ctx: InventoryContext, target_cover_days: float = 14.0) -> dict:
    assessment = evaluate_stockout(ctx, target_cover_days=target_cover_days)
    user_prompt = build_stockout_prompt(
        medicine_name=ctx.medicine_name,
        current_stock=ctx.current_stock,
        daily_demand=ctx.daily_demand,
        lead_time_days=ctx.lead_time_days,
        reorder_point=assessment.reorder_point,
        days_of_cover=assessment.days_of_cover,
    )
    return {
        "system_prompt": SYSTEM_PROMPT,
        "user_prompt": user_prompt,
        "assessment": assessment,
        "has_api_key": bool(os.getenv("LLM_API_KEY")),
    }


if __name__ == "__main__":
    sample = InventoryContext("Amoxicillin 500mg", 25, 10.0, 4)
    brief = prepare_restock_brief(sample)
    print("Status:", brief["assessment"].status)
    print("Recommended Order Qty:", brief["assessment"].recommended_order_qty)
    print("\n--- Prompt ---\n" + brief["user_prompt"])
