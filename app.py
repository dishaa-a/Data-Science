import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


st.set_page_config(page_title="Analytics Dashboard", layout="wide")

st.title("Lightweight Data Exploration Dashboard")

# Load CSV file
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Data Preview")
    st.dataframe(df.head())

    # Basic dataset info
    st.subheader("Dataset Info")
    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())

    # Column analysis
    st.subheader("Column Analysis")

    numeric_cols = df.select_dtypes(include=np.number).columns.tolist()

    if numeric_cols:
        selected_col = st.selectbox("Select numeric column", numeric_cols)

        # Summary stats
        st.write(df[selected_col].describe())

        # Histogram
        fig = px.histogram(df, x=selected_col, nbins=30, title=f"Distribution of {selected_col}")
        st.plotly_chart(fig, use_container_width=True)

    # Correlation heatmap
    if len(numeric_cols) > 1:
        st.subheader("Correlation Heatmap")
        corr = df[numeric_cols].corr()

        fig = px.imshow(corr, text_auto=True, aspect="auto", title="Correlation Matrix")
        st.plotly_chart(fig, use_container_width=True)

    # Data filtering
    st.subheader("Filter Data")

    col_filter = st.selectbox("Filter column", df.columns)

    unique_vals = df[col_filter].dropna().unique()
    selected_val = st.selectbox("Select value", unique_vals)

    filtered_df = df[df[col_filter] == selected_val]

    st.write("Filtered Data")
    st.dataframe(filtered_df)

    # Download filtered data
    csv = filtered_df.to_csv(index=False).encode('utf-8')

    st.download_button(
        "Download Filtered Data",
        data=csv,
        file_name="filtered_data.csv",
        mime="text/csv"
    )

else:
    st.info("Upload a CSV file to begin analysis")