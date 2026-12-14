import requests

url1 = 'https://api.agify.io'
url2 = 'https://api.genderize.io'
payload = {'name': 'Sasha'}

try:
    response_name = requests.get(url1, params=payload, timeout=5)
    response_name.raise_for_status()
    data_name = response_name.json()

    response_gender = requests.get(url2, params=payload, timeout=5)
    response_gender.raise_for_status()
    data_gender = response_gender.json()

    name = data_name.get("name")
    age = data_name.get("age")
    probability = data_gender.get("probability") * 100

    print(f"Цель: {name}. Вероятный возраст: {age}")
    print(f"Вероятность женского пола: {probability:.1f}%")

except requests.exceptions.Timeout:
    print("Сервер залип, время вышло")
except requests.exceptions.HTTPError as e:
    print(f"Ошибка http {e}")
except requests.exceptions.ConnectionError:
    print("Нет связи с сервером")
except requests.exceptions.RequestException as e:
    print(f"Непредвиденная ошибка {e}")
