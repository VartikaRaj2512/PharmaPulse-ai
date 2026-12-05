import argparse
import os
from src.context import InventoryContext
from src.prompts import SYSTEM_PROMPT, build_stockout_prompt
from src.stockout import evaluate_stockout


def generate_llm_guidance(system_prompt: str, user_prompt: str) -> str | None:
    api_key = os.getenv("LLM_API_KEY")
    if not api_key:
        return None
    # Replace this stub with your preferred SDK/HTTP call using api_key, system_prompt, and user_prompt
    return f"[LLM ready with key configured] Prompt length: {len(user_prompt)} chars"


def prepare_restock_brief(
    ctx: InventoryContext,
    target_cover_days: float = 14.0,
    use_llm: bool = False,
) -> dict:
    assessment = evaluate_stockout(ctx, target_cover_days=target_cover_days)
    user_prompt = build_stockout_prompt(
        medicine_name=ctx.medicine_name,
        current_stock=ctx.current_stock,
        daily_demand=ctx.daily_demand,
        lead_time_days=ctx.lead_time_days,
        reorder_point=assessment.reorder_point,
        days_of_cover=assessment.days_of_cover,
    )
    llm_response = generate_llm_guidance(SYSTEM_PROMPT, user_prompt) if use_llm else None
    return {
        "system_prompt": SYSTEM_PROMPT,
        "user_prompt": user_prompt,
        "assessment": assessment,
        "has_api_key": bool(os.getenv("LLM_API_KEY")),
        "llm_response": llm_response,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="PharmaPulse AI stockout restock assistant")
    parser.add_argument("--medicine", default="Amoxicillin 500mg")
    parser.add_argument("--stock", type=int, default=25)
    parser.add_argument("--demand", type=float, default=10.0)
    parser.add_argument("--lead-time", type=int, default=4)
    parser.add_argument("--buffer", type=float, default=1.2)
    parser.add_argument("--target-days", type=float, default=14.0)
    parser.add_argument("--llm", action="store_true", help="Include LLM guidance if LLM_API_KEY is set")
    args = parser.parse_args()

    ctx = InventoryContext(
        medicine_name=args.medicine,
        current_stock=args.stock,
        daily_demand=args.demand,
        lead_time_days=args.lead_time,
        safety_buffer=args.buffer,
    )
    brief = prepare_restock_brief(ctx, target_cover_days=args.target_days, use_llm=args.llm)
    print("Status:", brief["assessment"].status)
    print("Recommended Order Qty:", brief["assessment"].recommended_order_qty)
    print("\n--- Prompt ---\n" + brief["user_prompt"])
    if brief["llm_response"]:
        print("\n--- LLM Guidance ---\n" + brief["llm_response"])


if __name__ == "__main__":
    main()
