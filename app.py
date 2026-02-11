import streamlit as st
import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity

# Load data
cleaned_df = pd.read_csv("data/cleaned/cleaned_data.csv")
encoded_df = pd.read_csv("data/cleaned/encoded_data.csv")

# Load encoder
with open("models/encoder.pkl", "rb") as f:
    encoder = pickle.load(f)

# Compute similarity


st.title("Swiggy Restaurant Recommendation System")

# User Inputs
city = st.selectbox("Select City", cleaned_df["city"].unique())
cuisine = st.selectbox("Select Cuisine", cleaned_df["cuisine"].unique())
rating = st.slider("Minimum Rating", 0.0, 5.0, 3.0)
cost = st.number_input("Maximum Cost", min_value=0, value=500)

if st.button("Recommend"):

    # Create input dataframe (categorical only)
    input_df = pd.DataFrame({
        "city": [city],
        "cuisine": [cuisine]
    })

    # Encode categorical input
    encoded_input_cat = encoder.transform(input_df)
    encoded_input_cat_df = pd.DataFrame(
        encoded_input_cat,
        columns=encoder.get_feature_names_out(["city", "cuisine"])
    )

    # Create full input row (numerical + encoded categorical)
    input_numeric = pd.DataFrame([[rating, 0, cost]],
                                 columns=["rating", "rating_count", "cost"])

    encoded_input_full = pd.concat(
        [input_numeric, encoded_input_cat_df],
        axis=1
    )

    # Make sure columns match encoded_df
    encoded_input_full = encoded_input_full.reindex(
        columns=encoded_df.columns,
        fill_value=0
    )

    # Compute similarity ONLY between input and dataset
    similarity_scores = cosine_similarity(encoded_input_full, encoded_df)

    # Get top 5 similar restaurants
    top_indices = similarity_scores[0].argsort()[-5:][::-1]

    st.subheader("Recommended Restaurants")

    for i in top_indices:
        st.write("Name:", cleaned_df.iloc[i]["name"])
        st.write("City:", cleaned_df.iloc[i]["city"])
        st.write("Cuisine:", cleaned_df.iloc[i]["cuisine"])
        st.write("Rating:", cleaned_df.iloc[i]["rating"])
        st.write("Cost:", cleaned_df.iloc[i]["cost"])
        st.write("---")
