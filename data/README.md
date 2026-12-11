# Data

| Path | Description |
|---|---|
| `sample/coffee_shop_sales_sample.csv` | Deterministic synthetic dataset (seed 42, 1,500 rows) with the same schema and headline patterns as the original analysis. Regenerate with `python scripts/generate_sample_data.py`. |
| *(your file)* | Drop your own `cleaned_data.xlsx` / CSV here (or pass `--data <path>`) to analyse the real data. It must contain the columns listed in the main README. |

> The original `cleaned_data.xlsx` was never committed to this repo, which is
> why the sample generator exists — the pipeline runs end-to-end out of the box.
