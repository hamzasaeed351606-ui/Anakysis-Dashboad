# processing.py - Handles data cleaning and processing

import pandas as pd  # Work with tabular data


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing values and return a cleaned copy of the data."""
    # Work on a copy so the original data stays unchanged
    df = df.copy()

    # pandas reads Namibia's country code "NA" as a missing value, so restore it
    df.loc[df["Country"] == "Namibia", "Country_code"] = "NA"

    # Fill missing WHO regions with "Unknown"
    df["WHO_region"] = df["WHO_region"].fillna("Unknown")

    # Fill missing values in numerical columns with the column median
    num_cols = ["New_cases", "Cumulative_cases", "New_deaths", "Cumulative_deaths"]
    for col in num_cols:
        df[col] = df[col].fillna(df[col].median())

    return df