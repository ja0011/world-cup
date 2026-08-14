import pandas as pd

# Matches on/after this date are the 2026 World Cup itself. Excluding them
# stops the model from partly "predicting" a team's WC games using their own
# WC results (look-ahead bias / data leakage).
WC2026_START = '2026-06-01'

df = pd.read_csv('data/processed/transformed_results.csv')
df['date'] = pd.to_datetime(df['date'])
df = df[df['date'] < WC2026_START]

# Build a "long" version: one row per team per match, not one row per match
home = df[['date', 'home_team', 'home_score', 'away_score', 'match_weight']].rename(
    columns={'home_team': 'team', 'home_score': 'goals_for', 'away_score': 'goals_against'})
away = df[['date', 'away_team', 'away_score', 'home_score', 'match_weight']].rename(
    columns={'away_team': 'team', 'away_score': 'goals_for', 'home_score': 'goals_against'})

team_matches = pd.concat([home, away], ignore_index=True)

# Weighted average goals for/against per team
team_strength = team_matches.groupby('team').apply(
    lambda x: pd.Series({
        'avg_goals_for': (x['goals_for'] * x['match_weight']).sum() / x['match_weight'].sum(),
        'avg_goals_against': (x['goals_against'] * x['match_weight']).sum() / x['match_weight'].sum(),
        'matches_played': len(x)
    })
).reset_index()

# Filter out teams with too few matches to be statistically reliable
reliable_teams = team_strength[team_strength['matches_played'] >= 20]

print(reliable_teams.sort_values('avg_goals_for', ascending=False).head(10))
print(f"\nTotal reliable teams: {len(reliable_teams)}")

reliable_teams.to_csv('data/processed/team_strength.csv', index=False)