import csv
import os
from pathlib import Path
from src.context import InventoryContext

DATASET_SLUG = "algozenith/indian-pharmacy-demand-and-stockout-forecasting"
DEFAULT_SAFETY_BUFFER = 1.2


def _load_dotenv_if_present(env_path: str = ".env") -> None:
    path = Path(env_path)
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k, v = k.strip(), v.strip().strip('"').strip("'")
        if k and k not in os.environ:
            os.environ[k] = v


def fetch_kaggle_dataset(
    slug: str = DATASET_SLUG,
    dest_dir: str = ".kaggle_cache",
    force_refresh: bool = False,
) -> Path:
    _load_dotenv_if_present()
    out_path = Path(dest_dir)
    out_path.mkdir(parents=True, exist_ok=True)
    if (
        not force_refresh
        and (out_path / "dispensing.csv").exists()
        and (out_path / "drugs.csv").exists()
    ):
        return out_path
    try:
        from kaggle.api.kaggle_api_extended import KaggleApi
    except ImportError as exc:
        raise RuntimeError("Install the kaggle package first: pip install kaggle") from exc
    api = KaggleApi()
    api.authenticate()
    api.dataset_download_files(slug, path=str(out_path), unzip=True, quiet=False)
    return out_path


def load_csv_rows(csv_path: Path, limit: int = 10) -> list[dict]:
    with csv_path.open(mode="r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return [row for idx, row in enumerate(reader) if idx < limit]


def load_drug_lookup(cache_dir: Path) -> dict[str, str]:
    drugs_path = cache_dir / "drugs.csv"
    if not drugs_path.exists():
        return {}
    lookup: dict[str, str] = {}
    with drugs_path.open(mode="r", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            lower = {str(k).strip().lower(): v for k, v in row.items() if k is not None}
            did = str(lower.get("drug_id") or lower.get("id") or "").strip()
            dname = str(
                lower.get("drug_name") or lower.get("medicine_name") or lower.get("name") or did
            ).strip()
            if did:
                lookup[did] = dname
    return lookup


def _pick_value(lower_row: dict[str, str], keys: tuple[str, ...]) -> str | None:
    for k in keys:
        if k in lower_row and lower_row[k] not in (None, ""):
            return str(lower_row[k]).strip()
    for col, val in lower_row.items():
        if val not in (None, "") and any(k in col for k in keys):
            return str(val).strip()
    return None


def _parse_float(raw: str | None, default: float = 0.0) -> float:
    if raw is None:
        return default
    cleaned = "".join(ch for ch in raw if ch.isdigit() or ch in ".-")
    try:
        return float(cleaned)
    except ValueError:
        return default


def rows_to_contexts(
    rows: list[dict],
    safety_buffer: float = DEFAULT_SAFETY_BUFFER,
    default_lead_time_days: int = 4,
    drug_lookup: dict[str, str] | None = None,
) -> list[InventoryContext]:
    lookup = drug_lookup or {}
    contexts: list[InventoryContext] = []
    for row in rows:
        lower_row = {str(k).strip().lower(): v for k, v in row.items() if k is not None}
        raw_id = _pick_value(lower_row, ("drug_id", "medicine_id", "sku", "id"))
        raw_name = _pick_value(
            lower_row,
            ("medicine_name", "drug_name", "medicine", "drug", "product_name", "product", "item"),
        )
        name = raw_name or (lookup[raw_id] if raw_id and raw_id in lookup else raw_id) or "Unknown Medicine"
        raw_stock = _pick_value(
            lower_row,
            ("stock_on_hand", "closing_stock", "current_stock", "stock", "inventory", "available_qty", "on_hand"),
        )
        stock = max(0, int(round(_parse_float(raw_stock, default=0.0))))
        raw_daily = _pick_value(lower_row, ("daily_demand", "avg_daily_demand", "daily_sales"))
        raw_weekly = _pick_value(
            lower_row,
            ("demand", "weekly_demand", "units_sold", "sales", "quantity_sold", "dispensed"),
        )
        if raw_daily is not None:
            daily_demand = max(0.0, _parse_float(raw_daily, default=0.0))
        elif raw_weekly is not None:
            daily_demand = max(0.0, _parse_float(raw_weekly, default=0.0) / 7.0)
        else:
            daily_demand = 0.0
        raw_lead = _pick_value(lower_row, ("lead_time_days", "lead_time", "supplier_lead_time"))
        lead_time = max(1, int(round(_parse_float(raw_lead, default=float(default_lead_time_days)))))

        raw_stockout = str(
            _pick_value(lower_row, ("stockout", "is_stockout", "stockout_flag")) or ""
        ).strip().lower()
        stockout_flagged = raw_stockout in {"1", "true", "yes"}

        raw_dispensed = _pick_value(
            lower_row, ("units_dispensed", "dispensed_units", "dispensed")
        )
        demand_shortfall = 0
        if raw_weekly is not None and raw_dispensed is not None:
            demand_shortfall = max(
                0,
                int(
                    round(
                        _parse_float(raw_weekly, default=0.0)
                        - _parse_float(raw_dispensed, default=0.0)
                    )
                ),
            )

        dispense_status = _pick_value(lower_row, ("dispense_status", "status"))
        expiry_date = _pick_value(lower_row, ("expiry_date", "expiration_date"))
        record_date = _pick_value(lower_row, ("date", "record_date"))

        contexts.append(
            InventoryContext(
                medicine_name=name,
                current_stock=stock,
                daily_demand=daily_demand,
                lead_time_days=lead_time,
                safety_buffer=safety_buffer,
                stockout_flagged=stockout_flagged,
                demand_shortfall=demand_shortfall,
                dispense_status=dispense_status,
                expiry_date=expiry_date,
                record_date=record_date,
            )
        )
    return contexts