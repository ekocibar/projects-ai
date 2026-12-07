from pathlib import Path

import pandas as pd


def clean_bestsellers(df: pd.DataFrame) -> pd.DataFrame:
    """Remove duplicate rows and standardize columns used by the app."""
    df = df.drop_duplicates()
    df = df.rename(
        columns={"Name": "Title", "Year": "Publication Year", "User Rating": "Rating"}
    )
    df["Price"] = df["Price"].astype(float)
    return df


def load_bestsellers() -> pd.DataFrame:
    """Read and clean the CSV stored beside this module."""
    csv_path = Path(__file__).with_name("bestsellers.csv")
    return clean_bestsellers(pd.read_csv(csv_path))
