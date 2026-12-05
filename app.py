import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="K-Drama Analytics",
    page_icon="🎬",
    layout="wide"
)

df = pd.read_csv("kdramas_cleaned.csv")

st.title("🎬 Beyond the Screen")
st.subheader("Korean Drama Analytics")

st.write("SDU University | Data Science Final Project")

st.divider()

col1, col2 = st.columns(2)

col1.metric("Total K-Dramas", len(df))
col2.metric("Total Variables", len(df.columns))

st.header("Explore Our Dataset")

st.dataframe(df, use_container_width=True)

st.caption("Data source: Doramaland")
