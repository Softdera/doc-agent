import requests

try:
    response = requests.get(
        "https://api.github.com/users/Softdera", timeout=10)

    response.raise_for_status()
    data = response.json()
    print(data["login"], data["public_repos"])
except requests.exceptions.RequestException as e:
    print("The request failed:", e)
