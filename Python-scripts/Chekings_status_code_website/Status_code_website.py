from datetime import datetime
import requests
import time


def CheckingStatus(url):

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            status = f"UP код: {response.status_code}"
        else:
            status = f"DOWN код: {response.status_code}"

    except requests.exceptions.Timeout:
        status = "Превышенно время ожидания"
    except requests.exceptions.ConnectionError:
        status = "Неудалось подключиться"
    except Exception as E:
        status = f"Неизвестная ошибка {E}"

    with open("Status_code_website", "a") as f:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{now}] [{url}] --- [{status}]\n")

    return status


sites = [
    "https://google.com",
    "https://httpbin.org/status/200",
    "https://httpbin.org/status/500",
    "http://blablabla123.com",
    "http://localhost:8000",
]

while True:

    for site in sites:
        Status = CheckingStatus(site)
        print(f"[{site}] --- [{Status}]")
        time.sleep(1)
    time.sleep(60)
