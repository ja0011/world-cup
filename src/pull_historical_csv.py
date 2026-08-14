import pandas as pd

url = 'https://raw.githubusercontent.com/martj42/international_results/master/results.csv'
hist = pd.read_csv(url)

print(hist.head())
print(f"\nTotal rows: {len(hist)}")

hist.to_csv('data/raw/historical_results.csv', index=False)