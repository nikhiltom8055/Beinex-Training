import requests


def get_user():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1"
    )
    response.raise_for_status()
    return response.json()
