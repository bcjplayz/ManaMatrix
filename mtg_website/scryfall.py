import requests

# Scryfall API address
API_URL = "https://api.scryfall.com"

# Request a card by name
def get_card(card_name):
    url = f"{API_URL}/cards/named"

    params = {
        "fuzzy": card_name
    }

    headers = {
        "User-Agent": "ManaMatrix/0.1",
        "Accept": "application/json"
    }

    try:
        response = requests.get(
            url,
            params=params,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        print(f"API connection error: {error}")
        return None