import requests

API_FOOTBALL_KEY = "357406736de9b26bba2c380e947d8a8f"
TELEGRAM_TOKEN = "8770767530:AAEm9E6rvuWTvTQ9Q0ht0kUJHVTfD11aYso"
CHAT_ID = "1046265257"

def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": message
    })

def check_scores():
    url = "https://v3.football.api-sports.io/fixtures?live=all"
    headers = {
        "x-apisports-key": API_FOOTBALL_KEY
    }

    response = requests.get(url, headers=headers)
    data = response.json()

    for item in data.get("response", []):
        home = item["teams"]["home"]["name"]
        away = item["teams"]["away"]["name"]
        league = item["league"]["name"]
        minute = item["fixture"]["status"].get("elapsed")
        home_goals = item["goals"]["home"]
        away_goals = item["goals"]["away"]

        if home_goals is None or away_goals is None:
            continue

        if (home_goals == 2 and away_goals == 1) or (home_goals == 1 and away_goals == 2):
            message = f"""Skor 2-1 oldu!

{home} {home_goals}-{away_goals} {away}
Lig: {league}
Dakika: {minute if minute else "Bilinmiyor"}"""

            send_telegram(message)

check_scores()
