import streamlit as st
import joblib

model = joblib.load("model.pkl")

st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠"
)

st.title("🏠 House Price Predictor")
st.write("Enter the details of your house to estimate its price.")

area = st.number_input(
    "Area (sq ft)",
    min_value=100.0,
    step=100.0
)

bedrooms = st.number_input(
    "Number of Bedrooms",
    min_value=1,
    step=1
)

bathrooms = st.number_input(
    "Number of Bathrooms",
    min_value=1,
    step=1
)

age = st.number_input(
    "House Age (years)",
    min_value=0,
    step=1
)

if st.button("🔮 Predict Price"):

    prediction = model.predict([
        [area, bathrooms, bedrooms, age]
    ])[0]

    st.success(
        f"Estimated House Price: ₹{prediction:,.2f}"
    )