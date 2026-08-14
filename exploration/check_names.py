import pandas as pd

strength = pd.read_csv('data/processed/team_strength.csv')
fixtures = pd.read_csv('data/raw/wc2026_fixtures.csv')

print("Team strength sample names:")
print(strength['team'].head(10).tolist())

print("\nFixture team codes sample:")
print(fixtures['home_team'].unique()[:10])