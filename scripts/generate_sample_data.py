#!/usr/bin/env python3
"""Generate a realistic sample dataset matching the original schema.

The original ``cleaned_data.xlsx`` was never committed, so this script
creates a deterministic synthetic dataset (seed=42) with the same columns
and the same headline patterns as the original analysis:

* Hell's Kitchen is the top store, Coffee the top category,
  Packaged Chocolate the lowest category,
* June is the highest month, February the lowest.

Usage
-----
    python scripts/generate_sample_data.py [--output PATH] [--rows N]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.config import SAMPLE_DATA_PATH, SAMPLE_N_ROWS, SAMPLE_SEED

STORES = {
    "Hell's Kitchen": 0.50,   # top store
    "Astoria": 0.30,
    "Lower East Side": 0.20,
}

CATEGORIES = {
    # category: (weight, [(product_type, price), ...])
    "Coffee": (0.45, [
        ("Latte", 3.50), ("Cappuccino", 3.75), ("Americano", 3.00),
        ("Espresso", 2.50), ("Mocha", 4.00),
    ]),
    "Bakery": (0.25, [
        ("Croissant", 3.00), ("Muffin", 2.75), ("Bagel", 2.50),
        ("Scone", 3.25),
    ]),
    "Drinking Chocolate": (0.15, [
        ("Hot Chocolate", 3.50), ("Iced Chocolate", 3.75),
    ]),
    "Loose Tea": (0.10, [
        ("Green Tea", 2.50), ("Herbal Tea", 2.75), ("Black Tea", 2.50),
    ]),
    "Packaged Chocolate": (0.05, [  # lowest category
        ("Chocolate Bar", 2.00), ("Chocolate Truffles", 5.00),
    ]),
}

# Month weights: February lowest, June highest (matches original insights).
MONTH_WEIGHTS = {1: 0.15, 2: 0.10, 3: 0.16, 4: 0.17, 5: 0.19, 6: 0.23}
# Peak trading hours: morning rush + early afternoon.
HOUR_WEIGHTS = {h: (5 if h in (8, 9, 10, 13, 14) else 1) for h in range(6, 20)}


def generate(n_rows: int = SAMPLE_N_ROWS, seed: int = SAMPLE_SEED) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    months = rng.choice(list(MONTH_WEIGHTS), size=n_rows, p=list(MONTH_WEIGHTS.values()))
    days = rng.integers(1, 29, size=n_rows)
    dates = pd.to_datetime({"year": 2023, "month": months, "day": days})

    hours = rng.choice(list(HOUR_WEIGHTS), size=n_rows, p=np.array(list(HOUR_WEIGHTS.values())) / sum(HOUR_WEIGHTS.values()))
    minutes = rng.integers(0, 60, size=n_rows)
    seconds = rng.integers(0, 60, size=n_rows)
    times = [f"{h:02d}:{m:02d}:{s:02d}" for h, m, s in zip(hours, minutes, seconds)]

    store_names = list(STORES)
    store_locations = rng.choice(store_names, size=n_rows, p=list(STORES.values()))
    store_ids = {"Hell's Kitchen": 1, "Astoria": 2, "Lower East Side": 3}

    cat_names = list(CATEGORIES)
    cat_weights = [CATEGORIES[c][0] for c in cat_names]
    categories = rng.choice(cat_names, size=n_rows, p=cat_weights)

    product_types, unit_prices = [], []
    for cat in categories:
        types = CATEGORIES[cat][1]
        idx = rng.integers(0, len(types))
        product_types.append(types[idx][0])
        unit_prices.append(types[idx][1])

    qty = rng.integers(1, 5, size=n_rows)
    unit_prices = np.array(unit_prices, dtype=float)

    return pd.DataFrame({
        "transaction_id": range(1, n_rows + 1),
        "transaction_date": dates.dt.strftime("%Y-%m-%d"),
        "transaction_time": times,
        "transaction_qty": qty,
        "store_id": [store_ids[s] for s in store_locations],
        "store_location": store_locations,
        "product_id": rng.integers(1, 30, size=n_rows),
        "product_category": categories,
        "product_type": product_types,
        "unit_price": unit_prices.round(2),
        "total_sales": (qty * unit_prices).round(2),
    })


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=SAMPLE_DATA_PATH)
    parser.add_argument("--rows", type=int, default=SAMPLE_N_ROWS)
    parser.add_argument("--seed", type=int, default=SAMPLE_SEED)
    args = parser.parse_args()

    df = generate(n_rows=args.rows, seed=args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(args.output, index=False)
    print(f"Wrote {len(df):,} rows to {args.output}")


if __name__ == "__main__":
    main()
