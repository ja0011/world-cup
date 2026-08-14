import json
import pandas as pd

with open("exploration/sample_response.json", "r") as f:
    data = json.load(f)

matches = []
for item in data["response"]:
    matches.append({
        "match_id": item["fixture"]["id"],
        "date": item["fixture"]["date"],
        "round": item["league"]["round"],
        "home_team": item["teams"]["home"]["name"],
        "away_team": item["teams"]["away"]["name"],
        "home_goals": item["goals"]["home"],
        "away_goals": item["goals"]["away"],
    })

df = pd.DataFrame(matches)
print(df.head())
print(f"\nTotal rows: {len(df)}")