import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import tkinter as tk
from tkinter import messagebox
from tmdbv3api import TMDb, Movie

# ------------------ TMDb Setup ------------------
tmdb = TMDb()
tmdb.api_key = "ef2a910d2ae41d1c7bf862e5e948b744"
tmdb.language = "en"
movie_api = Movie()

# ------------------ Genre Mapping ------------------
genre_map = {
    28: "Action",
    12: "Adventure",
    16: "Animation",
    35: "Comedy",
    80: "Crime",
    99: "Documentary",
    18: "Drama",
    10751: "Family",
    14: "Fantasy",
    36: "History",
    27: "Horror",
    10402: "Music",
    9648: "Mystery",
    10749: "Romance",
    878: "Sci-Fi",
    10770: "TV Movie",
    53: "Thriller",
    10752: "War",
    37: "Western"
}

# ------------------ Fetch Popular Movies ------------------
popular = movie_api.popular()  

data = {
    'movie_id': [m.id for m in popular],
    'title': [m.title for m in popular],
    'genres': [
        ", ".join([genre_map.get(gid, "") for gid in m.genre_ids]) if m.genre_ids else ""
        for m in popular
    ]
}

movies = pd.DataFrame(data)

# ------------------ TF-IDF and Similarity ------------------
tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(movies['genres'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)

# ------------------ Recommendation Function ------------------
def recommend_movie(title, top_n=3):
    if title not in movies['title'].values:
        return None
    idx = movies[movies['title'] == title].index[0]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:top_n+1]
    movie_indices = [i[0] for i in sim_scores]
    return movies['title'].iloc[movie_indices].tolist()

# ------------------ GUI ------------------
def show_recommendations():
    movie_name = entry.get().strip()
    if not movie_name:
        messagebox.showwarning("Input Error", "Please enter a movie name!")
        return
    
    recommendations = recommend_movie(movie_name)
    if recommendations:
        result_text = f"Movies similar to '{movie_name}':\n"
        result_text += "\n".join(f"- {movie}" for movie in recommendations)
        output_label.config(text=result_text)
    else:
        output_label.config(text=f"'{movie_name}' not found in movie list!")

root = tk.Tk()
root.title("Movie Recommendation System")
root.geometry("500x400")

tk.Label(root, text="Enter a movie name:", font=("Helvetica", 14)).pack(pady=10)
entry = tk.Entry(root, width=40, font=("Helvetica", 12))
entry.pack(pady=5)

tk.Button(root, text="Get Recommendations", command=show_recommendations, font=("Helvetica", 12)).pack(pady=10)
output_label = tk.Label(root, text="", font=("Helvetica", 12), justify="left")
output_label.pack(pady=20)

root.mainloop()
