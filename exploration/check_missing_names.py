import pandas as pd

strength = pd.read_csv('data/processed/team_strength.csv')
names = sorted(strength['team'].tolist())
matches = [n for n in names if 'czech' in n.lower()]
print(matches)

# Print likely partial matches for mismatched teams
keywords = ['Korea', 'Ivoire', 'Ivory', 'United States', 'rkiye', 'Turkey',
            'Cabo', 'Cape', 'Congo', 'Iran', 'Paraguay']

for kw in keywords:
    matches = [n for n in names if kw.lower() in n.lower()]
    print(f"{kw}: {matches}")