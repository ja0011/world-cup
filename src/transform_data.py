import pandas as pd
import numpy as np

df = pd.read_csv('data/processed/filtered_results.csv')
df['date'] = pd.to_datetime(df['date'])

# Give friendlies less weight than competitive matches
df['match_weight'] = np.where(df['tournament'] == 'Friendly', 0.4, 1.0)

print(df[['date', 'tournament', 'match_weight']].head())
print(f"\nWeight distribution:")
print(df['match_weight'].value_counts())

df.to_csv('data/processed/transformed_results.csv', index=False)