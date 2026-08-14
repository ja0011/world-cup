import requests
import pandas as pd

url = "https://raw.githubusercontent.com/26worldcup/26worldcup.github.io/main/public/data/teams.json"
response = requests.get(url)
data = response.json()

teams = data["teams"]

rows = []
for code, info in teams.items():
    rows.append({
        "code": code,
        "name": info["name"]["en"]
    })

df = pd.DataFrame(rows)
print(df.head(10))
print(f"\nTotal teams: {len(df)}")

df.to_csv("data/raw/team_code_map.csv", index=False)