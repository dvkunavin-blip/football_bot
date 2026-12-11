import requests
from config import API_KEY

# Ищем Месси в лиге MLS (США). ID лиги MLS = 253
# Вы также можете использовать ID других популярных лиг, например:
# 39 - Английская Премьер-лига
# 140 - Испанская Ла Лига
# 135 - Итальянская Серия А
url = "https://v3.football.api-sports.io/players?search=Messi&league=253&season=2023"
headers = {"x-apisports-key": API_KEY}

response = requests.get(url, headers=headers)
print("Статус ответа:", response.status_code)

data = response.json()
if data.get("results", 0) > 0:
    player = data["response"][0]["player"]
    print("Успех! Найден игрок:", player["name"])
else:
    print("Ошибка или игрок не найден. Ответ сервера:", data)