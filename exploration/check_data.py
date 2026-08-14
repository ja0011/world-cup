import pandas as pd

df = pd.read_csv('data/processed/filtered_results.csv')

print("Missing values per column:")
print(df.isnull().sum())

print(f"\nDuplicate rows: {df.duplicated().sum()}")

print(f"\nData types:")
print(df.dtypes)

print(f"\nUnique tournament types: {df['tournament'].nunique()}")
print(df['tournament'].value_counts().head(10))
