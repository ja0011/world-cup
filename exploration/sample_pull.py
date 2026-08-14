import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_FOOTBALL_KEY")

url = "https://v3.football.api-sports.io/fixtures"
headers = {"x-apisports-key": API_KEY}
params = {"league": 1, "season": 2022}  # League 1 = World Cup, season 2022

response = requests.get(url, headers=headers, params=params)
data = response.json()

# Save raw response for inspection
with open("exploration/sample_response.json", "w") as f:
    json.dump(data, f, indent=2)

print(f"Status: {response.status_code}")
print(f"Results returned: {data.get('results')}")