import os
import json
import time
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_FOOTBALL_KEY")

url = "https://v3.football.api-sports.io/fixtures"
headers = {"x-apisports-key": API_KEY}


league_ids = {
    "WC Qualification - CONCACAF": 31,
    "WC Qualification - Europe": 32,
    "WC Qualification - South America": 34,
    "WC Qualification - Africa": 29,
    "WC Qualification - Asia": 30,
    "WC Qualification - Oceania": 33,
    "WC Qualification - Intercontinental Playoffs": 37,
    "UEFA Nations League": 5,
    "Copa America": 9,
    "Euro Championship": 4,
    "Euro Championship - Qualification": 960,
    "Africa Cup of Nations": 6,
    "Africa Cup of Nations - Qualification": 36,
    "World Cup": 1,
}

seasons = [2022, 2023, 2024]

requests_to_make = [
    {"league": league_id, "season": season}
    for league_id in league_ids.values()
    for season in seasons
]

print(f"Total API calls planned: {len(requests_to_make)}")

all_matches = []

for params in requests_to_make:
    response = requests.get(url, headers=headers, params=params)
    data = response.json()

    print(f"League {params['league']}, Season {params['season']}: "
      f"{data.get('results')} matches, status {response.status_code}, "
      f"errors: {data.get('errors')}")

    if data.get("response"):
        all_matches.extend(data["response"])

    time.sleep(7) 

# Save combined raw results
with open("exploration/all_matches_raw.json", "w") as f:
    json.dump(all_matches, f, indent=2)

print(f"\nTotal matches collected: {len(all_matches)}")

