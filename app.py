# app.py - Streamlit user interface for the dashboard

import streamlit as st  # Build the web UI

from data import load_data  # Our data loading function from data.py

from processing import clean_data  # Our data cleaning function

# Page settings (browser tab title and full-width layout)
st.set_page_config(page_title="Analysis Dashboard", layout="wide")

# Main heading of the dashboard
st.title("📊 Analysis Dashboard")

# Cache the data so the CSV is not re-read on every interaction
get_data = st.cache_data(load_data)

# Load the data and show an error in the UI if the file is missing
try:
    df = get_data()
except FileNotFoundError as e:
    st.error(str(e))
    st.stop()  # Stop running the rest of the app

# Clean the loaded data
df = clean_data(df)

# Show the dataset size in two side-by-side columns
col1, col2 = st.columns(2)
col1.metric("Total Rows", f"{df.shape[0]:,}")  # Number of rows
col2.metric("Total Columns", df.shape[1])  # Number of columns

# Display the raw data as an interactive table
st.subheader("Data")
st.dataframe(df, use_container_width=True)