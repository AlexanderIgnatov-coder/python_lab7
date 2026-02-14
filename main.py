import json
import requests
from datetime import datetime


#QW 1
city_name = "Москва"
key = "2380bfe4dae352f1b75e45e5f4532721"
response = requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={key}&units=metric")
result = json.loads(response.text)
weather = result['weather'][0]['description']
temperature = result['main']['temp']
humidity = result['main']['humidity']
pressure = result['main']['pressure'] * 1000 // 1333


print(f"Погода в городе {city_name}:")
print(f"Описание: {weather}")
print(f"Температура: {temperature}°C")
print(f"Влажность: {humidity}%")
print(f"Давление: {pressure} мм рт. ст.")


#QW 2
key = "c793debe7a584e1f83d75028bedbd10d"
topic = input("Введите тему новости: ")
language = "ru"
page_size = 3
url = (f"https://newsapi.org/v2/everything?q={topic}&language={language}&pageSize={page_size}&apiKey={key}")
response = requests.get(url)
result = json.loads(response.text)
print(f"Всего найдено новостей: {result['totalResults']}\n")


if result["totalResults"] > 0:
    print(f"Последние новости по теме '{topic}':\n")
    for index, article in enumerate(result["articles"], start=1):
        print(f"Новость #{index}:")
        print(f"Источник: {article['source']['name']}")
        print(f"Автор: {article['author'] or 'Не указан'}")
        print(f"Заголовок: {article['title']}")
        print(f"Описание: {article['description']}")
        print(f"Ссылка на статью: {article['url']}")
        published_at = datetime.fromisoformat(article['publishedAt'].replace("Z", ""))
        print(f"Дата публикации: {published_at.strftime('%Y-%m-%d %H:%M:%S')}\n")
else:
    print(f"По вашему запросу '{topic}' новости отсутствуют")