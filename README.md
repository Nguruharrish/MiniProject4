Here is your complete README.md file.

You can copy and paste this into your README.md.

🍽️ Swiggy Restaurant Recommendation System

A machine learning-based restaurant recommendation system built using Python, Scikit-learn, and Streamlit.

This application recommends restaurants based on:

City

Cuisine

Minimum Rating

Maximum Cost

📌 Project Overview

This project builds a content-based recommendation system using:

Data Cleaning & Preprocessing

One-Hot Encoding

Cosine Similarity

Streamlit Web Application

The system suggests similar restaurants based on user preferences.

🚀 Features

Cleaned and preprocessed dataset

One-Hot Encoding for categorical features

Cosine similarity-based recommendation engine

Interactive Streamlit web interface

Optimized for large datasets using filtering

🛠️ Technologies Used

Python

Pandas

NumPy

Scikit-learn

Streamlit

Pickle

📂 Project Structure
swiggy-recommendation-system/
│
├── data/
│   ├── raw/
│   │   └── restaurants.csv
│   ├── cleaned/
│   │   ├── cleaned_data.csv
│   │   └── encoded_data.csv
│
├── models/
│   └── encoder.pkl
│
├── src/
│   ├── data_cleaning.py
│   ├── preprocessing.py
│
├── app.py
├── requirements.txt
└── README.md

⚙️ Installation & Setup
1️⃣ Clone Repository
git clone <your-repo-link>
cd swiggy-recommendation-system

2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run Data Cleaning
python src/data_cleaning.py

5️⃣ Run Preprocessing
python src/preprocessing.py

6️⃣ Run Streamlit App
streamlit run app.py


Open in browser:

http://localhost:8501

🧠 Recommendation Methodology

Clean dataset

Encode categorical variables using One-Hot Encoding

Combine encoded and numerical features

Use Cosine Similarity to compare user input with restaurant data

Filter by city to improve performance

Display top 5 recommended restaurants

📊 Data Preprocessing Steps

Removed duplicates

Replaced invalid values (--)

Converted numeric columns

Handled missing values using median/mode

One-Hot Encoded city and cuisine

Saved encoder as encoder.pkl

⚡ Performance Optimization

Avoided full similarity matrix computation

Computed similarity only between user input and filtered city data

Used Streamlit caching to speed up data loading

📈 Evaluation Criteria

Recommendation relevance

Application usability

Correct data alignment

Efficient performance with large datasets

👨‍💻 Author

Guru Harrish

📌 Future Improvements

Use Approximate Nearest Neighbors (ANN)

Add sorting by popularity

Deploy on Streamlit Cloud

Add restaurant images

Improve UI design

📜 License

This project is for educational purposes.