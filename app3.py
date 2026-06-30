import streamlit as st
import pandas as pd
import pickle
import numpy as np

# ---------------------- PAGE CONFIG ----------------------
st.set_page_config(
    page_title="House Rent Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Rent Prediction App")
st.write("Enter the property details below to predict the monthly rent.")

# ---------------------- LOAD MODEL ----------------------
pipe = pickle.load(open("pipe.pkl", "rb"))
df = pd.read_csv("final_data.csv")

# ---------------------- DROPDOWN VALUES ----------------------
cities = sorted(df["city"].unique())

# Select City
city = st.selectbox("Select City", cities)

# Locality according to selected city
localities = sorted(df[df["city"] == city]["locality"].unique())
locality = st.selectbox("Select Locality", localities)

furnishing_options = sorted(df["furnishing"].unique())
furnishing = st.selectbox("Furnishing",furnishing_options)


# ---------------------- NUMERIC INPUTS ----------------------
area = st.number_input(
    "Area (sq.ft)",
    min_value=100,
    max_value=10000,
    value=1000,
    step=50
)

beds = st.number_input(
    "Beds",
    min_value=1,
    max_value=10,
    value=2
)

bathrooms = st.number_input(
    "Bathrooms",
    min_value=1,
    max_value=10,
    value=2
)

balconies = st.number_input(
    "Balconies",
    min_value=0,
    max_value=10,
    value=1
)

bhk = st.number_input(
    "BHK",
    min_value=1,
    max_value=10,
    value=2
)

# ---------------------- PREDICTION ----------------------
if st.button("Predict Rent"):

    input_df = pd.DataFrame({
        "locality": [locality],
        "city": [city],
        "area": [area],
        "beds": [beds],
        "bathrooms": [bathrooms],
        "balconies": [balconies],
        "furnishing": [furnishing],
        "BHK": [bhk]
    })

    prediction = pipe.predict(input_df)

    st.success(f"🏠 Predicted Monthly Rent: ₹ {prediction[0][0]:,.2f}")