# data.py - Handles data extraction and loading

from pathlib import Path  # Build file paths that work on any OS

import pandas as pd  # Read and work with tabular data

# Path to the "data" folder, located next to this file
DATA_DIR = Path(__file__).parent / "data"


def load_data() -> pd.DataFrame:
    """Load the first CSV file found in the data folder."""
    # Find all CSV files and sort them by name
    csv_files = sorted(DATA_DIR.glob("*.csv"))

    # Stop with a clear message if there is no CSV file
    if not csv_files:
        raise FileNotFoundError(f"No CSV file found in: {DATA_DIR}")

    # Read the first CSV file into a DataFrame and return it
    return pd.read_csv(csv_files[0])