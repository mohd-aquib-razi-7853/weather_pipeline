import requests

from config import API_KEY, BASE_URL, CITIES


def fetch_weather(city):
    """Fetch weather data for a single city"""
    params = {"q": city, "appid": API_KEY, "units": "metric"}

    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data for {city}: {e}")
        return None


def extract_all_cities():
    """Fetch weather for all cities"""

    all_data = []
    for city in CITIES:
        data = fetch_weather(city)
        if data:
            all_data.append(data)
            print(f"fetched weather for {city} done")

    return all_data


if __name__ == "__main__":
    data = extract_all_cities()
    print(data)
