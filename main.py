import sys

from src.extraction.fetch_data import fetch_data, url


def main() -> int:
    print("Fetching earthquake data from USGS...")
    fetch_data(url)
   

if __name__ == "__main__":
    sys.exit(main())
