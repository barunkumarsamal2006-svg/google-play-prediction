# =========================================
# IMPORT LIBRARIES
# =========================================

import streamlit as st
import pandas as pd
import joblib

# =========================================
# LOAD FILES
# =========================================

model = joblib.load('decision_tree_model.pkl')

encoder = joblib.load('type_encoder.pkl')

# =========================================
# PAGE TITLE
# =========================================

st.title("📱 Google Play Store Prediction")

st.write("Predict whether app is Free or Paid")

# =========================================
# USER INPUTS
# =========================================

rating = st.slider(
    "App Rating",
    0.0,
    5.0,
    4.0
)

reviews = st.number_input(
    "Number of Reviews",
    min_value=0
)

installs = st.number_input(
    "Number of Installs",
    min_value=0
)

price = st.number_input(
    "Price",
    min_value=0.0
)

# =========================================
# CREATE DATAFRAME
# =========================================

input_data = pd.DataFrame([{
    'Rating': rating,
    'Reviews': reviews,
    'Installs': installs,
    'Price': price
}])

# =========================================
# PREDICT BUTTON
# =========================================

if st.button("Predict"):

    prediction = model.predict(input_data)

    result = encoder.inverse_transform(prediction)

    st.success(f"Prediction : {result[0]}")