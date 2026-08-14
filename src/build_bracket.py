import json
import pandas as pd

df = pd.read_csv('data/final/predictions_final.csv')
team_map = pd.read_csv('data/raw/team_code_map.csv').set_index('code')['name'].to_dict()

ROUND_ORDER = ['r32', 'r16', 'qf', 'sf', 'final']

def match_row(row):
    return {
        'match_num': int(row['match_num']),
        'home_code': row['home_team'],
        'away_code': row['away_team'],
        'home_name': team_map.get(row['home_team'], row['home_team']),
        'away_name': team_map.get(row['away_team'], row['away_team']),
        'home_score': int(row['home_score']),
        'away_score': int(row['away_score']),
        'actual_winner': row['actual_winner'],
        'predicted_winner': row['predicted_winner'],
        'correct': bool(row['actual_winner'] == row['predicted_winner']),
    }

bracket = {r: [match_row(row) for _, row in df[df['stage'] == r].sort_values('match_num').iterrows()]
           for r in ROUND_ORDER}
bracket['third'] = [match_row(row) for _, row in df[df['stage'] == 'third'].iterrows()]

with open('data/final/bracket.json', 'w') as f:
    json.dump(bracket, f, indent=2)

correct = sum(m['correct'] for r in ROUND_ORDER for m in bracket[r])
total = sum(len(bracket[r]) for r in ROUND_ORDER)
print(f"Knockout stage accuracy: {correct}/{total} = {correct/total:.1%}")
print("Saved data/final/bracket.json")
