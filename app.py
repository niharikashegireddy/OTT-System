import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("movies.csv")
movies['genres'] = movies['genres'].fillna('')

# TF-IDF and similarity
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies['genres'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
indices = pd.Series(movies.index, index=movies['title']).drop_duplicates()

# Recommendation function
def recommend_movies(title, cosine_sim=cosine_sim):
    idx = indices[title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:6]  # top 5 similar movies
    movie_indices = [i[0] for i in sim_scores]
    return movies['title'].iloc[movie_indices]

# UI Styling
st.set_page_config(page_title="OTT Personalization", page_icon="🎬", layout="centered")

st.title("🎬 OTT Review Personalization System")
st.markdown("### Find movies you will love based on your taste")

# Movie selection
movie_list = movies['title'].values
selected_movie = st.selectbox("Select a movie you like:", movie_list)

# Colorful button
if st.button("✨ Show Recommendations ✨"):
    recommendations = recommend_movies(selected_movie)

    st.success("Here are top recommendations for you!")

    for i, movie in enumerate(recommendations, 1):
        st.write(f"🎬 {i}. {movie}")