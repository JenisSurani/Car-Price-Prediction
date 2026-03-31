import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("car_price_predictor.pkl", "rb"))

st.title("🚗 Car Price Predictor")

year = st.number_input("Year of Purchase", min_value=1990, max_value=2025)
present_price = st.number_input("Present Price (in lakhs)")
kms_driven = st.number_input("Kilometers Driven")

fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG"])
seller_type = st.selectbox("Seller Type", ["Dealer", "Individual"])
transmission = st.selectbox("Transmission", ["Manual", "Automatic"])

fuel = 0 if fuel_type == "Petrol" else 1 if fuel_type == "Diesel" else 2
seller = 0 if seller_type == "Dealer" else 1
trans = 0 if transmission == "Manual" else 1

if st.button("Predict Price"):
    input_data = np.array([[year, present_price, kms_driven, fuel, seller, trans]])
    prediction = model.predict(input_data)
    st.success(f"Estimated Price: ₹ {prediction[0]:.2f} lakhs")