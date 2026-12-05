---
title: PharmaPulse-ai
emoji: 💊
colorFrom: teal
colorTo: indigo
sdk: gradio
sdk_version: 6.33.0
app_file: gradio_app.py
pinned: false
---

# PharmaPulse-ai

Offline-first pharmacy stockout risk assessment, partial-dispense alerting, and reorder assistant with a Gradio web UI, API endpoints, and optional Gemini restock guidance.

## Key Features

- **Deterministic Stockout Engine (`src/stockout.py`, `src/context.py`)**:
  - Computes `reorder_point = daily_demand * lead_time_days * safety_buffer` (default `safety_buffer = 1.2`) and `days_of_cover = current_stock / daily_demand`.
  - Classifies inventory into `CRITICAL`, `LOW_STOCK`, or `HEALTHY` and calculates `recommended_order_qty` for a configurable target cover window (default `14.0` days).
  - Flags dataset anomalies via `dataset_alerts`: `STOCKOUT_FLAGGED`, `PARTIAL_DISPENSE`, and `EXPIRY_RISK` (within 30 days of `record_date`).
- **Kaggle Pharmacy Dataset Integration (`src/dataset_loader.py`)**:
  - Loads `dispensing.csv` and maps `drug_id` via `drugs.csv` from `algozenith/indian-pharmacy-demand-and-stockout-forecasting` into `.kaggle_cache/`.
- **Gradio UI & REST/Client Endpoints (`gradio_app.py`)**:
  - **Manual / API Assessment** (`/assess_stockout`): evaluate any medicine and stock scenario.
  - **Cached Kaggle Row Inspector** (`/inspect_cached_row`): inspect cached rows from `.kaggle_cache/dispensing.csv`.
  - **Quota Guardrail**: `use_llm=False` is the default across all endpoints and UI tabs.
- **Optional Gemini Guidance (`src/assistant.py`, `src/prompts.py`)**:
  - Calls `gemini-2.5-flash` via `google-genai` only when `use_llm=True` / `--llm` is requested and a valid `LLM_API_KEY` is configured.

## Project Structure

```text
PharmaPulse-ai/
├── gradio_app.py          # Gradio 6.33.0 web UI & API (/assess_stockout, /inspect_cached_row)
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variable template
└── src/
    ├── assistant.py       # CLI runner & optional Gemini restock brief generator
    ├── context.py         # InventoryContext dataclass & dataset anomaly flags
    ├── dataset_loader.py  # Kaggle downloader & CSV-to-InventoryContext mapper
    ├── prompts.py         # System & stockout prompt builders
    └── stockout.py        # Reorder point & stockout status evaluation
```

## Quick Start

1. **Install dependencies** (Python 3.10+):
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment (optional)**:
   Copy `.env.example` to `.env` and set `LLM_API_KEY` if you want Gemini guidance (plus `KAGGLE_USERNAME` / `KAGGLE_KEY` if downloading fresh data from Kaggle).

3. **Run the Gradio Web App**:
   ```bash
   python gradio_app.py
   ```
   Binds to `0.0.0.0:${PORT:-7860}` (open `http://127.0.0.1:7860` locally).

4. **Run the CLI Assistant**:
   ```bash
   python -m src.assistant --medicine "Amoxicillin 500mg" --stock 25 --demand 10 --lead-time 4
   ```
   Optional flags:
   - `--llm`: include Gemini guidance if `LLM_API_KEY` is set
   - `--from-kaggle --limit 5`: download and evaluate rows from the Kaggle dataset
