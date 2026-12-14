import json
import logging
import time
from datetime import date
from pathlib import Path
import requests

URL = "https://api.open-meteo.com/v1/forecast"

CITIES = {
     "Delhi": (28.61, 77.21),
    "Mumbai": (19.08, 72.88),
    "Bengaluru": (12.97, 77.59),
    "Kolkata": (22.57, 88.36),
    "Jaipur": (26.91, 75.79),
}

OUT_DIR = Path.home() /"de"/"data"/"raw"

logging.basicConfig(
    level=logging.INFO,
    format = "%(asctime)s %(levelname)-8s %(message)s",

)
log=logging.getLogger("fetch_weather")

def fetch_city(city,lat,lon,retries=3):
    params = {
        "latitude" : lat,
        "longitude" : lon,
        "current" : "temperature_2m,rain,wind_speed_10m",
    }
    for attempt in range(1, retries+1):
        try:
            r=requests.get(URL, params=params,timeout=10)
            if r.status_code == 200:
                return r.json()["current"]
            if r.status_code < 500 and r.status_code!=429:
                log.error("%s: cleint error %s, not retrying",city,r.status_code,attempt)
                return None
            log.warning("%s: server returned %s (attempt %d)", city, r.status_code, attempt)
        except requests.RequestException as e:
            log.warning("%s: network error %s (attempt %d)", city, e, attempt)
        time.sleep(2 ** attempt)
    log.error("%s: giving up after %d attempts", city, retries)
    return None

def main():
    OUT_DIR.mkdir(parents=True,exist_ok=True)
    results=[]
    for city,(lat,lon) in CITIES.items():
        current = fetch_city(city,lat,lon)
        if current is None:
            continue
        current["city"] = city
        results.append(current)
        log.info("%s:  %.1f C, rain %.1f mm", city, current["temperature_2m"],current["rain"])
    out_file = OUT_DIR / f"weather_{date.today()}.json"
    out_file.write_text(json.dumps(results, indent=2))
    log.info("Saved %d/%d cities to %s", len(results), len(CITIES), out_file)

if __name__== "__main__":
    main()        

            
            

