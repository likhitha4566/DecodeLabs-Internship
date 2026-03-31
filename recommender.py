import pandas as pd
import numpy as np
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend():
    # Load dataset
    df = pd.read_csv(r"C:\Users\hp\Desktop\DECODE LAB INTERNSHIP\Recommendation System\data.csv")

    # Convert text to vectors
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(df["skills"])

    # User input
    user_input = input("Enter your skills: ").lower()
    user_vector = vectorizer.transform([user_input])

    # Similarity calculation
    similarity = cosine_similarity(user_vector, vectors)

    # Get top 3 matches
    top_indices = np.argsort(similarity[0])[::-1][:3]

    print("\nRecommended Roles:")
    for i in top_indices:
        print("-", df["role"][i])


if __name__ == "__main__":
    recommend()
print(os.getcwd())    