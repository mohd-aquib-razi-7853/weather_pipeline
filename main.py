import schedule
import time
from extract import extract_all_cities
from transfrom import transform_weather
from load import create_table, load_weather

def run_pipeline():
    print("=== Weather Pipeline Starting ===")
    
    print("\n[1/3] Extracting data...")
    raw = extract_all_cities()
    
    print("\n[2/3] Transforming data...")
    clean = transform_weather(raw)
    
    print("\n[3/3] Loading into PostgreSQL...")
    create_table()
    load_weather(clean)
    
    print("\n=== Pipeline Complete  ===")


schedule.every(1).hours.do(run_pipeline)


run_pipeline()

print("\nScheduler running... Pipeline will run every hour.")
print("Press Ctrl+C to stop.\n")

while True:
    schedule.run_pending()
    time.sleep(60)