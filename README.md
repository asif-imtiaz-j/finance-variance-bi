# Finance Variance Analytics (Power BI + SQL)

## Problem
Finance leaders need a governed view of **budget vs. actuals**, variance drivers, and a repeatable, auditable reporting process.

## Data
- `data/budget.csv` and `data/actuals.csv` (toy samples)
- Modeled as **star schema**: `FactFinancials`, `DimDate`, `DimDept`

## Method
- ETL (Python) **etl/prepare_data.py** merges raw CSVs, validates schema/nulls/dupes, and outputs `data/processed/FactFinancials.csv`
- SQL model in `sql/model.sql` defines star schema tables for a warehouse
- **Power BI** semantic model with DAX measures:
  - `Variance = [Actual Amount] - [Budget Amount]`
  - `Variance % = DIVIDE([Variance], [Budget Amount])`
  - `YTD Actual = TOTALYTD([Actual Amount], 'DimDate'[Date])`
  - `Rolling 12 = CALCULATE([Actual Amount], DATESINPERIOD('DimDate'[Date], MAX('DimDate'[Date]), -12, MONTH))`
- **RLS** by department using `DimDept[DeptKey]`

## Results (draft)
- Baseline dashboard with Exec Summary, Variance Drill, KPI Tiles
- Target outcomes:
  - **Month-end prep ↓ 40%**
  - **Clarifications ↓ 30%** via KPI glossary

## Run Steps (stub)
1) `pip install -r requirements.txt`
2) `python etl/prepare_data.py`
3) Build/import a Power BI model using `data/processed/FactFinancials.csv` + Dim tables from `sql/model.sql` (or mimic in Power BI)
