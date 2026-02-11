import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

# Load encoded data
encoded_df = pd.read_csv("data/cleaned/encoded_data.csv")

# Compute similarity matrix
similarity_matrix = cosine_similarity(encoded_df)

def get_recommendations(index, top_n=5):
    similarity_scores = list(enumerate(similarity_matrix[index]))
    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
    
    # Skip first (same restaurant)
    similarity_scores = similarity_scores[1:top_n+1]
    
    restaurant_indices = [i[0] for i in similarity_scores]
    return restaurant_indices
