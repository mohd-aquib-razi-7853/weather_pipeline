import psycopg2

from config import DB_CONFIG


def create_table():
    """Create weather table if not exists"""
    sql = """
         CREATE TABLE IF NOT EXISTS weather_data (
            id SERIAL PRIMARY KEY,
            city VARCHAR(100),
            country VARCHAR(10),
            temperature DECIMAL(5,2),
            feels_like DECIMAL(5,2),
            humidity INT,
            pressure INT,
            weather_main VARCHAR(50),
            weather_description VARCHAR(100),
            wind_speed DECIMAL(5,2),
            fetched_at TIMESTAMP WITH TIME ZONE
        )
    """
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute(sql)
    conn.commit()
    cur.close()
    conn.close()
    print("table ready")


def load_weather(data):
    """Insert transform data into postgreSQL"""
    sql = """
         INSERT INTO weather_data 
        (city, country, temperature, feels_like, humidity, 
         pressure, weather_main, weather_description, 
         wind_speed, fetched_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    for row in data:
        cur.execute(
            sql,
            (
                row["city"],
                row["country"],
                row["temperature"],
                row["feels_like"],
                row["humidity"],
                row["pressure"],
                row["weather_main"],
                row["weather_description"],
                row["wind_speed"],
                row["fetched_at"],
            ),
        )
    conn.commit()
    cur.close()
    conn.close()
    print(f"Loaded {len(data)} records")


if __name__ == "__main__":
    from extract import extract_all_cities
    from transfrom import transform_weather

    raw = extract_all_cities()
    clean = transform_weather(raw)
    create_table()
    load_weather(clean)
