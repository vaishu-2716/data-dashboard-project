import streamlit as st
import pandas as pd

st.title("📊 Business Data Dashboard")

# Load data
data = pd.read_csv("data.csv")

# Show raw data
if st.checkbox("Show Data"):
    st.write(data)

# Sales chart
st.subheader("Sales Over Time")
st.line_chart(data["Sales"])

# Profit chart
st.subheader("Profit Over Time")
st.bar_chart(data["Profit"])

# Filter by region
region = st.selectbox("Select Region", data["Region"].unique())
filtered_data = data[data["Region"] == region]

st.subheader(f"Data for {region}")
st.write(filtered_data)