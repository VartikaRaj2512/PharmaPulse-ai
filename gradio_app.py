import csv
import os
from pathlib import Path
import gradio as gr
from src.assistant import prepare_restock_brief
from src.context import InventoryContext
from src.dataset_loader import load_drug_lookup, rows_to_contexts

CACHE_DIR = Path(".kaggle_cache")
DISPENSING_CSV = CACHE_DIR / "dispensing.csv"

PASTEL_CSS = """
:root {
  --bg-page: #FAF8FF;
  --bg-card: #FFFFFF;
  --bg-mint: #E6F4F1;
  --bg-lavender: #EEF2FF;
  --bg-peach: #FFF4E5;
  --border-pastel: #D8E0F0;
  --text-ink: #1E293B;
  --text-muted: #475569;
  --accent-teal: #0F766E;
  --accent-indigo: #4338CA;
}

body, .gradio-container {
  background-color: var(--bg-page) !important;
  color: var(--text-ink) !important;
  font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
}

.pp-banner {
  background: linear-gradient(120deg, var(--bg-mint) 0%, var(--bg-lavender) 55%, var(--bg-peach) 100%);
  border: 1.5px solid var(--border-pastel);
  border-radius: 14px;
  padding: 18px 22px;
  margin-bottom: 12px;
}

.pp-banner h1, .pp-banner p {
  color: var(--text-ink) !important;
  margin: 0;
}

.pp-kpi-row {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 12px;
}

.pp-kpi {
  border: 1.5px solid var(--border-pastel);
  border-radius: 12px;
  padding: 12px 14px;
  color: var(--text-ink) !important;
}

.pp-kpi.mint { background-color: var(--bg-mint); }
.pp-kpi.lavender { background-color: var(--bg-lavender); }
.pp-kpi.peach { background-color: var(--bg-peach); }

.pp-kpi-title {
  font-size: 0.78rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--text-muted) !important;
}

.pp-kpi-val {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--text-ink) !important;
  margin-top: 2px;
}

.gr-panel, .gr-box, .gr-form {
  background-color: var(--bg-card) !important;
  border: 1px solid var(--border-pastel) !important;
  border-radius: 12px !important;
  color: var(--text-ink) !important;
}

label, p, .prose {
  color: var(--text-ink) !important;
}
[role="tab"] {
  color: var(--text-ink) !important;
  font-weight: 600 !important;
}

button.primary, button[variant="primary"] {
  background-color: var(--accent-teal) !important;
  color: #FFFFFF !important;
  border: none !important;
  font-weight: 600 !important;
}

button.primary:hover, button[variant="primary"]:hover {
  background-color: #115E59 !important;
}
"""


def _load_cached_rows() -> list[dict]:
    if not DISPENSING_CSV.exists():
        return []
    with DISPENSING_CSV.open(mode="r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


CACHED_ROWS = _load_cached_rows()
DRUG_LOOKUP = load_drug_lookup(CACHE_DIR)


def assess_stockout(
    medicine_name: str,
    current_stock: int,
    daily_demand: float,
    lead_time_days: int,
    target_cover_days: float = 14.0,
    safety_buffer: float = 1.2,
    use_llm: bool = False,
) -> dict:
    ctx = InventoryContext(
        medicine_name=medicine_name.strip() or "Unknown Medicine",
        current_stock=max(0, int(current_stock)),
        daily_demand=max(0.0, float(daily_demand)),
        lead_time_days=max(1, int(lead_time_days)),
        safety_buffer=float(safety_buffer),
    )
    brief = prepare_restock_brief(
        ctx,
        target_cover_days=float(target_cover_days),
        use_llm=bool(use_llm),
    )
    assessment = brief["assessment"]
    return {
        "medicine": ctx.medicine_name,
        "status": assessment.status,
        "recommended_order_qty": assessment.recommended_order_qty,
        "reorder_point": round(assessment.reorder_point, 2),
        "days_of_cover": round(assessment.days_of_cover, 2),
        "dataset_alerts": ctx.dataset_alerts,
        "demand_shortfall": ctx.demand_shortfall,
        "llm_guidance": brief["llm_response"] or "Skipped (use_llm=False to save Free Tier quota)",
    }


def inspect_cached_row(row_index: int, use_llm: bool = False) -> dict:
    idx = int(row_index)
    if not CACHED_ROWS:
        return {"error": "No cached dispensing.csv found in .kaggle_cache"}
    if idx < 0 or idx >= len(CACHED_ROWS):
        return {"error": f"Row index {idx} out of range (0..{len(CACHED_ROWS) - 1})"}

    ctx = rows_to_contexts([CACHED_ROWS[idx]], drug_lookup=DRUG_LOOKUP)[0]
    brief = prepare_restock_brief(ctx, use_llm=bool(use_llm))
    assessment = brief["assessment"]
    return {
        "row_index": idx,
        "medicine": ctx.medicine_name,
        "current_stock": ctx.current_stock,
        "daily_demand": round(ctx.daily_demand, 2),
        "lead_time_days": ctx.lead_time_days,
        "reorder_point": round(assessment.reorder_point, 2),
        "days_of_cover": round(assessment.days_of_cover, 2),
        "status": assessment.status,
        "recommended_order_qty": assessment.recommended_order_qty,
        "dataset_alerts": ctx.dataset_alerts,
        "demand_shortfall": ctx.demand_shortfall,
        "llm_guidance": brief["llm_response"] or "Skipped (use_llm=False to save Free Tier quota)",
    }


with gr.Blocks(title="PharmaPulse-ai") as demo:
    gr.HTML(
        """
        <div class="pp-banner">
          <h1>PharmaPulse-ai — Inventory Risk &amp; Restock API</h1>
          <p>Offline-first stockout, partial-dispense, and reorder intelligence with high-contrast pastel infographic UI.</p>
        </div>
        <div class="pp-kpi-row">
          <div class="pp-kpi mint">
            <div class="pp-kpi-title">Reorder Formula</div>
            <div class="pp-kpi-val">Demand × Lead × Buffer (1.2)</div>
          </div>
          <div class="pp-kpi lavender">
            <div class="pp-kpi-title">Offline Dataset Cache</div>
            <div class="pp-kpi-val">.kaggle_cache Ready</div>
          </div>
          <div class="pp-kpi peach">
            <div class="pp-kpi-title">Quota Guardrail</div>
            <div class="pp-kpi-val">LLM Off by Default</div>
          </div>
        </div>
        """
    )

    with gr.Tab("Manual / API Assessment"):
        with gr.Row():
            med_in = gr.Textbox(label="Medicine Name", value="D08")
            stock_in = gr.Number(label="Current Stock", value=2379, precision=0)
            demand_in = gr.Number(label="Daily Demand", value=349.0)
            lead_in = gr.Number(label="Lead Time (days)", value=4, precision=0)
        with gr.Row():
            target_in = gr.Number(label="Target Cover Days", value=14.0)
            buffer_in = gr.Number(label="Safety Buffer", value=1.2)
            llm_manual_in = gr.Checkbox(label="Use Gemini LLM (1 request)", value=False)
        run_manual_btn = gr.Button("Evaluate Risk", variant="primary")
        manual_out = gr.JSON(label="Assessment Output")
        run_manual_btn.click(
            fn=assess_stockout,
            inputs=[med_in, stock_in, demand_in, lead_in, target_in, buffer_in, llm_manual_in],
            outputs=manual_out,
            api_name="assess_stockout",
        )

    with gr.Tab("Cached Kaggle Row Inspector"):
        with gr.Row():
            row_idx_in = gr.Number(label="Row Index (e.g. 1133, 2889)", value=1133, precision=0)
            llm_row_in = gr.Checkbox(label="Use Gemini LLM (1 request)", value=False)
        run_row_btn = gr.Button("Inspect Cached Row", variant="primary")
        row_out = gr.JSON(label="Cached Row Output")
        run_row_btn.click(
            fn=inspect_cached_row,
            inputs=[row_idx_in, llm_row_in],
            outputs=row_out,
            api_name="inspect_cached_row",
        )

if __name__ == "__main__":
    port = int(os.getenv("PORT", "7860"))
    demo.launch(server_name="127.0.0.1", server_port=port, css=PASTEL_CSS)
