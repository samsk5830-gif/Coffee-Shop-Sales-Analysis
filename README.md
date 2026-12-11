# ☕ Coffee Shop Sales Analysis

> An end-to-end data analytics project that explores coffee shop sales performance — from raw transactions to KPIs, charts, and an interactive Power BI dashboard.

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-orange.svg)

---

## 📑 Table of Contents

- [About the Project](#-about-the-project)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Usage](#-usage)
- [Data](#-data)
- [Methodology](#-methodology)
- [Results & Key Insights](#-results--key-insights)
- [Visualizations](#-visualizations)
- [Power BI Dashboard](#-power-bi-dashboard)
- [Testing](#-testing)
- [Improvements Over the Original Notebook](#-improvements-over-the-original-notebook)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License](#-license)
- [Author](#-author)

---

## 📌 About the Project

This project analyses coffee shop transaction data to answer business questions such as:

- How does revenue trend month over month?
- Which store location and product category perform best?
- When do customers buy the most (hour of day / day of week)?
- What is the average transaction value?

It started as a Jupyter notebook + Power BI dashboard and has been rebuilt as a **reproducible, modular Python codebase** that runs end-to-end with a single command — no manual file uploads, no hidden steps.

## ✨ Features

- **One-command pipeline** — load → clean → analyse → chart → report (`python main.py`)
- **Modular codebase** — separate modules for loading, cleaning, analysis, charts, insights, and reporting (each independently testable)
- **Data validation** — schema checks with clear error messages for missing columns / bad files
- **Rich analysis** — KPIs, monthly trends with MoM growth, store & category breakdowns, product types, hourly & weekday patterns, store × category matrix
- **Auto-generated insights** — plain-English findings computed from the data, never hard-coded
- **Exportable outputs** — PNG charts, CSV tables, and a Markdown report in `outputs/`
- **Sample data generator** — deterministic synthetic dataset so anyone can run the project without the original Excel file
- **Unit tests** — 16 tests covering loading, cleaning, analysis, and insights
- **Interactive Power BI dashboard** — the original `.pbix` file is kept alongside the Python pipeline

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.9+ | Analysis language |
| Pandas / NumPy | Data manipulation & aggregation |
| Matplotlib | Charts (headless, saved to PNG) |
| openpyxl | Reading `.xlsx` input files |
| pytest | Unit tests |
| Power BI + DAX | Interactive dashboard (`Coffee_sales.pbix`) |
| Jupyter Notebook | Original exploratory analysis |

## 📁 Project Structure

```
Coffee-Shop-Sales-Analysis/
├── LICENSE                              # MIT License
├── README.md                            # This file
├── requirements.txt                     # Python dependencies
├── pyproject.toml                       # Project metadata & pytest config
├── main.py                              # Convenience entry point
├── coffee_shop_sales_analysis.ipynb     # Original exploratory notebook
├── Coffee_sales.pbix                    # Power BI dashboard
├── Screenshot 2026-11-06 180522.png     # Dashboard preview
│
├── src/                                 # Reusable analysis package
│   ├── config.py                        # Paths, schema, plot style
│   ├── data_loader.py                   # CSV/Excel loading + validation
│   ├── data_cleaning.py                 # Cleaning & feature engineering
│   ├── analysis.py                      # KPIs & grouped aggregations
│   ├── visualization.py                 # Matplotlib charts
│   ├── insights.py                      # Auto-generated findings
│   └── report.py                        # CSV + Markdown report export
│
├── scripts/
│   ├── generate_sample_data.py          # Create the sample dataset
│   └── run_analysis.py                  # Full pipeline CLI
│
├── tests/                               # pytest suite (16 tests)
│   ├── conftest.py
│   ├── test_data_loader.py
│   ├── test_data_cleaning.py
│   └── test_analysis.py
│
├── data/
│   └── sample/coffee_shop_sales_sample.csv   # Bundled sample data (1,500 rows)
│
└── outputs/                             # Generated (git-ignored)
    ├── figures/                         # PNG charts
    └── reports/                         # CSV tables + report.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or higher

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/samsk5830-gif/Coffee-Shop-Sales-Analysis.git
cd Coffee-Shop-Sales-Analysis

# 2. (Recommended) Create a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Run the Analysis

```bash
python main.py
# — or equivalently —
python scripts/run_analysis.py
```

This uses the bundled sample data (generating it first if needed) and writes charts + reports to `outputs/`.

## ▶️ Usage

```bash
# Regenerate the sample dataset
python scripts/generate_sample_data.py

# Analyse your own data (CSV or Excel with a "Transactions" sheet)
python scripts/run_analysis.py --data path/to/cleaned_data.xlsx

# Custom output directory
python scripts/run_analysis.py --output-dir my_outputs
```

| Flag | Default | Description |
|---|---|---|
| `--data` | `data/sample/coffee_shop_sales_sample.csv` | Input CSV/Excel file |
| `--output-dir` | `outputs/` | Where charts & reports are written |
| `--generate-sample` | off | Regenerate sample data before running |

## 🗄️ Data

The pipeline expects a transactions table with these columns:

| Column | Type | Description |
|---|---|---|
| `transaction_id` | int | Unique transaction identifier |
| `transaction_date` | date | Date of the transaction |
| `transaction_time` | time | Time of the transaction (`HH:MM:SS`) |
| `transaction_qty` | int | Quantity of items purchased |
| `store_id` | int | Store identifier |
| `store_location` | string | Store location (e.g. Hell's Kitchen) |
| `product_id` | int | Product identifier |
| `product_category` | string | Category (Coffee, Bakery, …) |
| `product_type` | string | Product type (Latte, Croissant, …) |
| `unit_price` | float | Price per unit |
| `total_sales` | float | `transaction_qty × unit_price` |

> **Note:** the original `cleaned_data.xlsx` was never committed to this repo.
> `data/sample/coffee_shop_sales_sample.csv` is a deterministic synthetic
> dataset (seed 42) with the same schema and headline patterns, so the
> project runs out of the box. Point `--data` at your real file to analyse
> the actual data.

## 🔬 Methodology

**Cleaning** (`src/data_cleaning.py`)

1. Drop exact duplicate rows and duplicate `transaction_id` values
2. Coerce numeric columns; drop unparseable rows
3. Parse dates/times; drop rows with invalid values
4. Drop rows missing store/category/product information
5. Engineer features: `month`, `month_name`, `weekday`, `hour`

**KPIs** (`src/analysis.py`)

| KPI | Definition |
|---|---|
| Total Revenue | Sum of `total_sales` |
| Total Transactions | Count of unique `transaction_id` |
| Total Items Sold | Sum of `transaction_qty` |
| Average Transaction Value | Total Revenue ÷ Total Transactions |
| Avg Items per Transaction | Total Items ÷ Total Transactions |

## 📊 Results & Key Insights

Results below are from the bundled sample dataset (1,500 transactions,
Jan–Jun 2023). They reproduce the original analysis's headline findings.

| KPI | Value |
|---|---|
| Total Revenue | $11,729.75 |
| Total Transactions | 1,500 |
| Total Items Sold | 3,670 |
| Average Transaction Value | $7.82 |
| Avg Items per Transaction | 2.45 |

**Key insights** (auto-generated by `src/insights.py`):

- 📅 **June** recorded the highest monthly sales ($2,880.50), while **February** recorded the lowest ($1,090.50).
- 🏪 **Hell's Kitchen** was the top-performing store location with $5,948.00 (50.7% of revenue).
- ☕ **Coffee** was the highest-selling product category ($5,657.75), while **Packaged Chocolate** was the lowest ($756.00).
- 🕑 Peak trading hour was **14:00**; **Monday** was the strongest day of the week.

## 📈 Visualizations

Generated by `src/visualization.py` into `outputs/figures/`:

| Chart | File |
|---|---|
| Monthly revenue trend | `monthly_sales.png` |
| Revenue by store location | `sales_by_store.png` |
| Revenue by product category | `sales_by_category.png` |
| Revenue by product type (Top 10) | `sales_by_product_type.png` |
| Revenue by hour of day | `sales_by_hour.png` |
| Revenue by day of week | `sales_by_weekday.png` |

## 📉 Power BI Dashboard

The original interactive dashboard is included as `Coffee_sales.pbix` (open in
Power BI Desktop). A preview is shown below:

![Power BI Dashboard Preview](Screenshot%202026-11-06%20180522.png)

## ✅ Testing

```bash
pip install pytest
pytest -v
```

16 tests cover data loading & schema validation, cleaning rules, KPI
calculations, aggregations, and insight generation.

## 🔧 Improvements Over the Original Notebook

The original repo contained a single notebook that depended on a manual
Google Colab file upload and an uncommitted Excel file. This rebuild adds:

| Area | Before | Now |
|---|---|---|
| Reproducibility | Colab `files.upload()` + missing `cleaned_data.xlsx` | One-command local pipeline + bundled sample data |
| Code organisation | 10 notebook cells, copy-pasted plots | Modular `src/` package with a CLI |
| Analysis depth | Monthly, store, category only | + Product type, hourly, weekday, MoM growth, store × category |
| Reliability | No validation or tests | Schema validation, data-quality report, 16 unit tests |
| Outputs | On-screen plots only | PNG charts, CSV tables, Markdown report |
| Insights | Hand-written in README | Auto-generated from the data |
| Project hygiene | No license, no `.gitignore` | MIT `LICENSE`, `.gitignore`, `requirements.txt`, `pyproject.toml` |

## 🗺️ Roadmap

- [ ] Add a Streamlit/Plotly interactive dashboard
- [ ] Forecasting (monthly revenue trend) with Prophet / ARIMA
- [ ] Customer segmentation (RFM analysis)
- [ ] CI pipeline (GitHub Actions: lint + test + run)
- [ ] Docker container for one-command execution

## 🤝 Contributing

Contributions are welcome! Please open an issue first to discuss larger
changes, keep functions pure and tested, and run `pytest` before submitting
a pull request.

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Samad Shaikh** — Computer Science Student | Aspiring Data Analyst
