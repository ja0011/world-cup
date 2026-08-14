import pandas as pd

df = pd.read_csv('data/raw/historical_results.csv')
df['date'] = pd.to_datetime(df['date'])

recent = df[df['date'] >= '2014-01-01']

print(f"Original rows: {len(df)}")
print(f"After filtering to 2014+: {len(recent)}")

recent.to_csv('data/processed/filtered_results.csv', index=False)