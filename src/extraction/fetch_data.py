import requests
import json

url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"

def fetch_data(url: str, timeout: float = 5.0) -> dict | None:
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        data =  response.json()
        # print(data["features"])
        # saving raw data
        with open("data/raw/raw_data.json", "w", encoding="utf-8") as f:
         json.dump(data, f, indent=2, ensure_ascii=False)
    except requests.exceptions.Timeout:
        print("Request timed out.")
    except requests.exceptions.ConnectionError:
        print("Network connection failed.")
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error occurred: {err}")
    except ValueError:
        # Raised by response.json() if the body is not valid JSON
        print("Response was not valid JSON.")
    except requests.exceptions.RequestException as err:
        # Catch-all for other requests-related errors
        print(f"Unexpected request error: {err}")

    return None