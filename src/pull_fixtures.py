import requests
import pandas as pd

url = "https://raw.githubusercontent.com/26worldcup/26worldcup.github.io/main/public/data/matches.json"
response = requests.get(url)
data = response.json()

matches = data["matches"]

rows = []
for m in matches:
    rows.append({
        "match_id": m["id"],
        "match_num": m["n"],
        "stage": m["stage"],
        "group": m["group"],
        "date": m["date"],
        "home_team": m["home"]["code"],
        "away_team": m["away"]["code"],
        "home_score": m["home"]["score"],
        "away_score": m["away"]["score"],
        "winner": m["winner"],
    })

df = pd.DataFrame(rows)
print(df.head())
print(f"\nTotal matches: {len(df)}")

df.to_csv("data/raw/wc2026_fixtures.csv", index=False)