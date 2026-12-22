
import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"


def fetch_all_users():
    try:
        response = requests.get(
            f"{BASE_URL}/users",
            timeout=10
        )
        response.raise_for_status()

        users = response.json()
        return users

    except requests.exceptions.RequestException as e:
        print("API Error:", e)
        return None


def fetch_user_by_id(user_id):
    try:
        response = requests.get(
            f"{BASE_URL}/users/{user_id}",
            timeout=10
        )
        response.raise_for_status()

        user = response.json()
        return user

    except requests.exceptions.RequestException as e:
        print("API Error:", e)
        return None


def save_users_to_file(users, filename="users.json"):
    try:
        with open(filename, "w") as file:
            json.dump(users, file, indent=4)

        print("Users saved successfully!")

    except OSError as e:
        print("File Error:", e)


def load_users_from_file(filename="users.json"):
    try:
        with open(filename, "r") as file:
            users = json.load(file)

        return users

    except FileNotFoundError:
        print("JSON file not found.")
        return None

    except json.JSONDecodeError:
        print("Invalid JSON file.")
        return None

    except OSError as e:
        print("File Error:", e)
        return None
