import pandas as pd
import pickle
from sklearn.preprocessing import OneHotEncoder

# Load cleaned data
df = pd.read_csv("data/cleaned/cleaned_data.csv")

categorical_cols = ["city", "cuisine"]
numerical_cols = ["rating", "rating_count", "cost"]

encoder = OneHotEncoder(sparse_output=False, handle_unknown="ignore")

encoded_cat = encoder.fit_transform(df[categorical_cols])

encoded_cat_df = pd.DataFrame(
    encoded_cat,
    columns=encoder.get_feature_names_out(categorical_cols)
)

encoded_df = pd.concat(
    [df[numerical_cols].reset_index(drop=True), encoded_cat_df],
    axis=1
)

# 🔴 VERY IMPORTANT LINE
encoded_df = encoded_df.fillna(0)

# Save encoder
with open("models/encoder.pkl", "wb") as f:
    pickle.dump(encoder, f)

# Save encoded data
encoded_df.to_csv("data/cleaned/encoded_data.csv", index=False)

print("Encoding completed successfully.")
