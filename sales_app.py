import streamlit as st
import pandas as pd

st.title("📊 Sales Dashboard")
st.subheader("Simple sales summary app")

data = {
    "Product": ["Laptop", "Phone", "Tablet", "Headphones", "Camera"],
    "Category": ["Electronics", "Electronics", "Electronics", "Accessories", "Electronics"],
    "Sales": [50000, 30000, 20000, 10000, 25000]
}

df = pd.DataFrame(data)

st.sidebar.header("Filter Options")
category = st.sidebar.selectbox("Select Category", df["Category"].unique())

filtered_df = df[df["Category"] == category]

st.write("### Filtered Data")
st.dataframe(filtered_df)

st.write("### Sales Chart")
st.line_chart(filtered_df["Sales"])
