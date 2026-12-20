"""Generate a SYNTHETIC year of daily cafe sales for the demo notebook.

The numbers are made up (seeded, so every run gives the same file). They are
shaped to look realistic: winter favours Chai, summer favours Juice, weekends
are busier, and the business grows slowly over the year.

Run from the project folder:
    python scripts/generate_data.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
OUT = Path(__file__).resolve().parent.parent / "data" / "store_sales.csv"

CITIES = {"Karachi": 1.30, "Lahore": 1.10, "Islamabad": 0.75}  # size of each branch
PRODUCTS = {
    # name: (price in PKR, base daily units, seasonal strength, peak month)
    "Chai":   (120, 90, 0.35, 1),   # peaks in winter
    "Coffee": (380, 35, 0.15, 12),
    "Samosa": (60, 70, 0.10, 3),
    "Juice":  (250, 30, 0.55, 6),   # peaks in summer
}


def main() -> None:
    rng = np.random.default_rng(SEED)
    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    rows = []
    for day_index, date in enumerate(dates):
        growth = 1 + 0.25 * day_index / len(dates)          # +25% across the year
        weekend = 1.35 if date.day_of_week >= 5 else 1.0      # Sat/Sun are busier
        for city, city_size in CITIES.items():
            for product, (price, base, strength, peak) in PRODUCTS.items():
                season = 1 + strength * np.cos(2 * np.pi * (date.month - peak) / 12)
                expected = base * city_size * growth * weekend * season
                units = int(rng.poisson(expected))
                rows.append((date.date(), city, product, units, price))

    df = pd.DataFrame(rows, columns=["date", "city", "product", "units", "price"])
    OUT.parent.mkdir(exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Wrote {len(df):,} rows to {OUT}")


if __name__ == "__main__":
    main()
