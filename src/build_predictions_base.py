import pandas as pd

strength = pd.read_csv('data/processed/team_strength.csv')
fixtures = pd.read_csv('data/raw/wc2026_fixtures.csv')
team_map = pd.read_csv('data/raw/team_code_map.csv')

# Attach full team names to the fixtures using the code map
fixtures = fixtures.merge(team_map, left_on='home_team', right_on='code').rename(
    columns={'name': 'home_team_name'}).drop(columns=['code'])
fixtures = fixtures.merge(team_map, left_on='away_team', right_on='code').rename(
    columns={'name': 'away_team_name'}).drop(columns=['code'])

# Now attach team strength for home and away teams
fixtures = fixtures.merge(
    strength.rename(columns={'team': 'home_team_name', 'avg_goals_for': 'home_atk', 'avg_goals_against': 'home_def'}),
    on='home_team_name', how='left'
)
fixtures = fixtures.merge(
    strength.rename(columns={'team': 'away_team_name', 'avg_goals_for': 'away_atk', 'avg_goals_against': 'away_def'}),
    on='away_team_name', how='left'
)

print(fixtures[['home_team_name', 'away_team_name', 'home_atk', 'home_def', 'away_atk', 'away_def']].head(10))

missing = fixtures[fixtures['home_atk'].isna() | fixtures['away_atk'].isna()]
print(f"\nMatches missing strength data: {len(missing)}")
if len(missing) > 0:
    print(missing[['home_team_name', 'away_team_name']])

fixtures.to_csv('data/final/predictions_base.csv', index=False)