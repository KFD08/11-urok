# HTTP-методы:
# GET
# POST
# PUT
# DELETE
# Коды ответов веб-сервера
# 404, 400, 429 - ошибки клиента;
# 500, 503 - ошибки сервера;
# 301 - перенаправление
# 200 - успешная операция

#import requests

def print_resp(a):
    print(f"Статус код: {a.status_code}")
    print(f"Текст ответа: {a.text}")
    print(a.url)

#response = requests.get('https://jsonplaceholder.typicode.com/posts/3')
#print(f"Статус код: {response.status_code}")
#print(f"Текст ответа: {response.text}")

#data = response.json()
#print(f"Заголовок поста: {data['title']}")

#payload = {'user': 'ivan', 'age': 25}
#response = requests.get('https://httpbin.org/get', params=payload)
#print(f"Статус код: {response.status_code}")
#print(f"Текст ответа: {response.text}")
#print(response.url)

#url = 'https://httpbin.org/post'
# json
#payload_json = {'title': 'foo', 'body': 'bar', 'userId': 3}
#response1 = requests.post(url, json=payload_json)
#print_resp(response1)

# Веб-форма
#payload_form = {'username': 'admin', 'password': 'secret'}
#response2 = requests.post(url, data=payload_form)
#print_resp(response2)

# zadanie 2 MyAwesomeUserAgent/1.0

import requests

#headerz = {
#    'User-Agent': 'MyAwesomeUserAgent/1.0',
#    'Authorization': 'Bearer MySecretToken'
#    }

#response = requests.get('https://api.github.com/user', headers=headerz)
#print_resp(response)

# Если сервер отвечает на запрос долго:

try:
    response = requests.get('url', timeout=5) # 5 секунд
    response.raise_for_status()
except requests.exceptions.Timeout:
    print("Сервер залип, время вышло")
except requests.exceptions.HTTPError as e:
    print(f"Ошибка http {e}")
except requests.exceptions.ConnectionError:
    print("Нет связи с сервером")
except requests.exceptions.RequestException as e:
    print(f"Непредвиденная ошибка {e}")


# Если нужно скачать очень большой видео-файл (видео в 8к) (важно, что файл
#должен быть бинарным(текстовый файл не бинарный))
url = 'http:site.com/downloads/large_movie.mp4'
with requests.get(url, stream = True) as r:
    r.raise_status()
    with open('video.mp4', wb) as f:
        for chunk in r.iter_content(chunk_size=8192):
            f.write(chunk)


# библиотека requests - синхронная
# Примеры асинхронных библиотек:
# aiohttp
# httpx - более современный аналог
