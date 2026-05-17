from datetime import datetime, timezone


def transform_weather(data):
    """Extract only what we need from raw API response"""
    transform = []

    for record in data:
        cleaned = {
            "city": record["name"],
            "country": record["sys"]["country"],
            "temperature": record["main"]["temp"],
            "feels_like": record["main"]["feels_like"],
            "humidity": record["main"]["humidity"],
            "pressure": record["main"]["pressure"],
            "weather_main": record["weather"][0]["main"],
            "weather_description": record["weather"][0]["description"],
            "wind_speed": record["wind"]["speed"],
            "fetched_at": datetime.now(timezone.utc),
        }

        transform.append(cleaned)

    return transform


if __name__ == "__main__":
    from extract import extract_all_cities

    raw = extract_all_cities()
    clean = transform_weather(raw)
    for row in clean:
        print(row)
