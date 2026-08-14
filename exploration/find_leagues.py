import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_FOOTBALL_KEY")

url = "https://v3.football.api-sports.io/leagues"
headers = {"x-apisports-key": API_KEY}

search_terms = ["World Cup - Qualification", "UEFA Nations League",
                "Copa America", "Euro Championship", "Africa Cup of Nations"]

for term in search_terms:
    response = requests.get(url, headers=headers, params={"search": term})
    data = response.json()
    print(f"\n--- Search: '{term}' ---")
    for league in data.get("response", []):
        info = league["league"]
        print(f"ID: {info['id']}, Name: {info['name']}, Type: {info['type']}")