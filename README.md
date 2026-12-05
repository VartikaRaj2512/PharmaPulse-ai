# 💊 PharmaPulse-ai

**Offline-first pharmacy stockout, partial-dispense, and reorder intelligence** featuring a high-contrast pastel Gradio UI (`Gradio 6.33.0` on `Python 3.14`), deterministic reorder thresholds (`safety_buffer=1.2`), cached Kaggle dataset support (`.kaggle_cache/dispensing.csv`), and optional Gemini restock guidance with `use_llm=False` by default to protect your Gemini Free Tier quota.

🌐 **Live Demo:** [https://pharmapulse-ai-l2y9.onrender.com](https://pharmapulse-ai-l2y9.onrender.com) *(Render Free tier — may take ~30–60s to wake if idle)*

---

## 🖼️ Working Demo Preview

![PharmaPulse-ai Live UI](assets/demo-ui.png)

---

## 📦 Key Features

- **⚡ Offline-First & Quota Safe**
  - Runs completely offline using deterministic stockout math (`reorder_point = daily_demand * lead_time_days * safety_buffer` with `safety_buffer=1.2` and `target_cover_days=14.0`).
  - `use_llm=False` by default across UI tabs, API endpoints, and programmatic calls so Gemini API quota is never spent unintentionally.
  - Reuses `.kaggle_cache/dispensing.csv` and `.kaggle_cache/drugs.csv` locally without redundant downloads.
- **📊 Manual / API Assessment Tab (`/assess_stockout`)**
  - Evaluates custom medicine stock scenarios (`medicine_name`, `current_stock`, `daily_demand`, `lead_time_days`, `target_cover_days`, `safety_buffer`, `use_llm`) and returns `status` (`CRITICAL`, `LOW_STOCK`, or `HEALTHY`), `recommended_order_qty`, `reorder_point`, `days_of_cover`, `dataset_alerts`, and `demand_shortfall`.
- **🧪 Cached Kaggle Row Inspector Tab (`/inspect_cached_row`)**
  - Inspects cached rows from `.kaggle_cache/dispensing.csv` (such as rows `2265`, `1133`, and `2889`) and surfaces `demand_shortfall` and `dataset_alerts` (`STOCKOUT_FLAGGED`, `PARTIAL_DISPENSE`, `EXPIRY_RISK`).

---

## 📁 Project Structure

```text
PharmaPulse-ai/
├── gradio_app.py                 # Gradio 6.33.0 pastel UI & API (/assess_stockout, /inspect_cached_row)
├── requirements.txt              # Python dependencies (gradio==6.33.0, google-genai, kaggle)
├── README.md                     # Project documentation
├── assets/
│   └── demo-ui.png               # Live Gradio UI screenshot
├── .env.example                  # Environment variable template (LLM_API_KEY, DEFAULT_SAFETY_BUFFER)
├── .kaggle_cache/
│   └── dispensing.csv            # Local cached Kaggle dispensing dataset (gitignored)
└── src/
    ├── context.py                # InventoryContext dataclass, reorder_point, days_of_cover, dataset_alerts
    ├── dataset_loader.py         # load_drug_lookup, rows_to_contexts, Kaggle CSV loader
    ├── assistant.py              # prepare_restock_brief, CLI runner, optional Gemini integration
    ├── prompts.py                # System and stockout prompt builders
    └── stockout.py               # evaluate_stockout & StockoutAssessment
```

---

## ⚡ Local Setup & Run

```bash
git clone https://github.com/VartikaRaj2512/PharmaPulse-ai.git
cd PharmaPulse-ai
pip install -r requirements.txt
python gradio_app.py
```

- Launches on `0.0.0.0:${PORT:-7860}` (open `http://127.0.0.1:7860` locally).
- *(Optional)* Copy `.env.example` to `.env` and set `LLM_API_KEY` only if you want to opt in to Gemini guidance (`use_llm=True` or `--llm`).
- **CLI usage**:
  ```bash
  python -m src.assistant --medicine "Amoxicillin 500mg" --stock 25 --demand 10 --lead-time 4
  ```

---

## 🧪 Programmatic API Example (`gradio_client`)

Keep `use_llm=False` to evaluate stockouts and inspect cached Kaggle rows with zero Gemini API usage:

```python
from gradio_client import Client

client = Client("http://127.0.0.1:7860/")

# 1. Manual assessment (/assess_stockout)
manual = client.predict(
    medicine_name="D08",
    current_stock=2379,
    daily_demand=349.0,
    lead_time_days=4,
    target_cover_days=14.0,
    safety_buffer=1.2,
    use_llm=False,
    api_name="/assess_stockout",
)
print(manual)

# 2. Cached Kaggle row inspection (/inspect_cached_row)
for row_index in (2265, 1133, 2889):
    row = client.predict(
        row_index=row_index,
        use_llm=False,
        api_name="/inspect_cached_row",
    )
    print(row)
```

---

## 🚀 Free Deployment (Render)

- **Live App**: [https://pharmapulse-ai-l2y9.onrender.com](https://pharmapulse-ai-l2y9.onrender.com)

`PharmaPulse-ai` includes a [render.yaml](render.yaml) Blueprint configured for Render's **Free** tier (no credit card required):

1. Push `main` to GitHub (`git push origin main`).
2. Sign in at [render.com](https://render.com) with GitHub.
3. Click **New + → Blueprint** (or **Web Service**), select `VartikaRaj2512/PharmaPulse-ai`, and deploy.
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python gradio_app.py` (automatically binds `0.0.0.0:$PORT` with `use_llm=False` by default)
4. *(Optional)* Add `LLM_API_KEY` in the Render service's **Environment** settings if you want to enable Gemini guidance when `use_llm=True`.

