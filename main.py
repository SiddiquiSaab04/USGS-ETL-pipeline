import sys

from src.extraction.fetch_data import fetch_data, url
from src.transformation.transform_data import transform
from src.validators.validate_data import validate
from src.sql.create_table import create_table_fn


def main() -> int:
    # print("Fetching earthquake data from USGS...")
    fetch_data(url)
    # print("transformation")
    df = transform()
    # print(df.head())
    # print(df.shape)
    validate(df)
    create_table_fn()


   

if __name__ == "__main__":
    sys.exit(main())
