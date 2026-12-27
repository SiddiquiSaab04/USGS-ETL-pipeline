import sys

from src.extraction.fetch_data import fetch_data, url
from src.transformation.transform_data import transform


def main() -> int:
    print("Fetching earthquake data from USGS...")
    fetch_data(url)
    print("transformation")
    df = transform()
    print(df.head())
    print(df.shape)

   

if __name__ == "__main__":
    sys.exit(main())
