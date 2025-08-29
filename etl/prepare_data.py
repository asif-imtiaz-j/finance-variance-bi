import pandas as pd
from pathlib import Path

RAW = Path('data')
OUT = Path('data/processed')
OUT.mkdir(parents=True, exist_ok=True)

budget = pd.read_csv(RAW / 'budget.csv')
actuals = pd.read_csv(RAW / 'actuals.csv')

# Basic schema checks
assert set(['Dept','Account','Month','BudgetAmount']).issubset(budget.columns)
assert set(['Dept','Account','Month','ActualAmount']).issubset(actuals.columns)

# Merge on Dept, Account, Month
df = pd.merge(budget, actuals, on=['Dept','Account','Month'], how='outer')

# Fill nulls with 0 for numeric amounts
for col in ['BudgetAmount','ActualAmount']:
    if col in df.columns:
        df[col] = df[col].fillna(0.0)

# Write processed fact-like file
df.to_csv(OUT / 'FactFinancials.csv', index=False)
print('Wrote', OUT / 'FactFinancials.csv')
