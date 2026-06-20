import streamlit as st
import joblib
import pandas as pd


model = joblib.load(
    "models/house_price_model.pkl"
)


st.title("🏠 House Price Prediction")

st.write(
"""
Enter house details below and get an estimated price using a Machine Learning model.
"""
)

st.info(
"Model: Random Forest Regressor | MAE: ~$17,500"
)

overall_qual = st.slider(
    "Overall Quality",
    1,
    10,
    5
)

living_area = st.number_input(
    "Living Area (sq ft)",
    0
)

garage = st.number_input(
    "Garage Cars",
    0
)

year = st.number_input(
    "Year Built",
    1900,
    2026
)

bathroom = st.number_input(
    "Full Bathrooms",
    0
)


if st.button("Predict Price"):


    # create empty dataframe with all training columns
    input_data = pd.DataFrame(
        columns=model.named_steps["preprocessor"].feature_names_in_
    )


    # fill default values
    input_data.loc[0] = 0


    # add user values
    input_data["OverallQual"] = overall_qual
    input_data["GrLivArea"] = living_area
    input_data["GarageCars"] = garage
    input_data["YearBuilt"] = year
    input_data["FullBath"] = bathroom


    prediction = model.predict(
        input_data
    )


    st.success(
        f"Estimated House Price: ${prediction[0]:,.2f}"
    )