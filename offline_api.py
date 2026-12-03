"""
offline_api.py

REST API examples for assessor inspection only.
These functions are NOT called by the application.
No live server connection is required.
"""

import requests

BASE_URL = "https://example.invalid"
TOKEN = "placeholder_token"


def get_learner(learner_id):
    """GET one learner record"""

    url = f"{BASE_URL}/api/learner/{learner_id}"

    headers = {
        "Authorization": f"Bearer {TOKEN}"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=5
        )

        if response.status_code == 200:
            return response.json()

        print(f"GET failed: {response.status_code}")

    except requests.RequestException as e:
        print("GET error:", e)


def post_learner(learner_data):
    """POST a new learner"""

    url = f"{BASE_URL}/api/learner"

    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(
            url,
            json=learner_data,
            headers=headers,
            timeout=5
        )

        if response.status_code in [200, 201]:
            print("Learner created")

        else:
            print(f"POST failed: {response.status_code}")

    except requests.RequestException as e:
        print("POST error:", e)


def put_learner(learner_id, learner_data):
    """PUT update an existing learner"""

    url = f"{BASE_URL}/api/learner/{learner_id}"

    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.put(
            url,
            json=learner_data,
            headers=headers,
            timeout=5
        )

        if response.status_code == 200:
            print("Learner updated")

        else:
            print(f"PUT failed: {response.status_code}")

    except requests.RequestException as e:
        print("PUT error:", e)


def delete_learner(learner_id):
    """DELETE learner"""

    url = f"{BASE_URL}/api/learner/{learner_id}"

    headers = {
        "Authorization": f"Bearer {TOKEN}"
    }

    try:
        response = requests.delete(
            url,
            headers=headers,
            timeout=5
        )

        if response.status_code == 200:
            print("Learner deleted")

        else:
            print(f"DELETE failed: {response.status_code}")

    except requests.RequestException as e:
        print("DELETE error:", e)