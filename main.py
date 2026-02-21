import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv("movies.csv")

# Fill missing genres
movies['genres'] = movies['genres'].fillna('')

# Create TF-IDF matrix based on genres
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies['genres'])

# Compute cosine similarity
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# Mapping from movie title to index
indices = pd.Series(movies.index, index=movies['title']).drop_duplicates()

# Recommendation function
def recommend_movies(title, cosine_sim=cosine_sim):
    idx = indices[title]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:6]  # top 5 similar movies
    movie_indices = [i[0] for i in sim_scores]
    return movies['title'].iloc[movie_indices]

# Example: Recommend movies similar to "Toy Story (1995)"
# Ask user for a movie
user_movie = input("Enter a movie you like: ")

# Check if movie exists
if user_movie in movies['title'].values:
    recommended = recommend_movies(user_movie)
    print("\nTop 5 recommended movies for you:")
    print(recommended)
else:
    print("Movie not found in database. Please type exactly as shown in dataset.")