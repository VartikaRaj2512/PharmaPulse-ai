import argparse
import os
from pathlib import Path
from src.context import InventoryContext
from src.dataset_loader import (
    DATASET_SLUG,
    fetch_kaggle_dataset,
    load_csv_rows,
    load_drug_lookup,
    rows_to_contexts,
)
from src.prompts import SYSTEM_PROMPT, build_stockout_prompt
from src.stockout import evaluate_stockout


def _load_dotenv_if_present(env_path: str = ".env") -> None:
    path = Path(env_path)
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = val


def generate_llm_guidance(system_prompt: str, user_prompt: str) -> str | None:
    _load_dotenv_if_present()
    api_key = os.getenv("LLM_API_KEY")
    if not api_key or api_key == "your_api_key_here" or api_key.startswith("your_real_"):
        return None
    try:
        from google import genai
        from google.genai import types
    except ImportError:
        return "[Install google-genai to enable live Gemini calls: pip install google-genai]"

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.2,
        ),
    )
    return (response.text or "").strip() or None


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


def _find_dispensing_csv(cache_dir: Path) -> Path | None:
    preferred = cache_dir / "dispensing.csv"
    if preferred.exists():
        return preferred
    csv_files = sorted(cache_dir.rglob("*.csv"))
    return csv_files[0] if csv_files else None


def main() -> None:
    parser = argparse.ArgumentParser(description="PharmaPulse AI stockout restock assistant")
    parser.add_argument("--medicine", default="Amoxicillin 500mg")
    parser.add_argument("--stock", type=int, default=25)
    parser.add_argument("--demand", type=float, default=10.0)
    parser.add_argument("--lead-time", type=int, default=4)
    parser.add_argument("--buffer", type=float, default=1.2)
    parser.add_argument("--target-days", type=float, default=14.0)
    parser.add_argument("--from-kaggle", action="store_true", help="Fetch and evaluate rows from Kaggle dataset")
    parser.add_argument("--limit", type=int, default=5, help="Max rows to evaluate from Kaggle CSV")
    parser.add_argument("--llm", action="store_true", help="Include Gemini guidance if LLM_API_KEY is set")
    args = parser.parse_args()

    if args.from_kaggle:
        cache_dir = fetch_kaggle_dataset(DATASET_SLUG)
        csv_file = _find_dispensing_csv(cache_dir)
        if not csv_file:
            print("No CSV file found in", cache_dir)
            return
        drug_lookup = load_drug_lookup(cache_dir)
        contexts = rows_to_contexts(
            load_csv_rows(csv_file, limit=args.limit),
            safety_buffer=args.buffer,
            default_lead_time_days=args.lead_time,
            drug_lookup=drug_lookup,
        )
        for ctx in contexts:
            brief = prepare_restock_brief(ctx, target_cover_days=args.target_days, use_llm=args.llm)
            print(
                f"{ctx.medicine_name} | Status: {brief['assessment'].status} | "
                f"Order Qty: {brief['assessment'].recommended_order_qty}"
            )
            if brief["llm_response"]:
                print("  LLM:", brief["llm_response"])
        return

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
