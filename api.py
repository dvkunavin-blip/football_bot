import requests
from config import API_KEY

BASE_URL = "https://v3.football.api-sports.io"
HEADERS = {"x-apisports-key": API_KEY}

def get_teams(league_id: int) -> dict | None:
    url = f"{BASE_URL}/teams?league={league_id}&season=2023"
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get("results", 0) == 0: return None
        return {item["team"]["id"]: item["team"]["name"] for item in data["response"]}
    except requests.exceptions.RequestException:
        return None

def get_squad(team_id: int) -> list | None:
    url = f"{BASE_URL}/players/squads?team={team_id}"
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get("results", 0) == 0: return None
        return data["response"][0]["players"]
    except requests.exceptions.RequestException:
        return None

def get_player_stats(player_id: int) -> dict | None:
    url = f"{BASE_URL}/players?id={player_id}&season=2023"
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get("results", 0) == 0: return None
        return data["response"][0]
    except requests.exceptions.RequestException:
        return None

def get_top_scorers(league_id: int) -> list | None:
    url = f"{BASE_URL}/players/topscorers?league={league_id}&season=2023"
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get("results", 0) == 0: return None
        return data["response"]
    except requests.exceptions.RequestException:
        return None