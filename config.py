import os

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
CITIES = ["Delhi", "Kolkata", "Patna"]
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "port": os.getenv("DB_PORT"),
}
