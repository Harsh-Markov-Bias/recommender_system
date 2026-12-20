import os
import pickle
from pathlib import Path

import requests
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
PKL_DIR = BASE_DIR / "pkl"
PLACEHOLDER_POSTER = "https://via.placeholder.com/500x750?text=No+Poster"


def get_api_key():
    """Read the TMDB API key from the environment or Streamlit secrets."""
    key = os.getenv("TMDB_API_KEY")
    if key:
        return key
    try:
        return st.secrets["TMDB_API_KEY"]
    except Exception:
        return None


TMDB_API_KEY = get_api_key()
if not TMDB_API_KEY:
    st.error("TMDB_API_KEY is not set. Add it as an environment variable or in .streamlit/secrets.toml.")
    st.stop()


def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"
    try:
        resp = requests.get(url, params={"api_key": TMDB_API_KEY, "language": "en-US"}, timeout=10)
        resp.raise_for_status()
        data = resp.json()
    except requests.RequestException:
        return PLACEHOLDER_POSTER, "Details unavailable right now."
    poster_path = data.get("poster_path")
    movie_overview = data.get("overview", "")
    full_path = "https://image.tmdb.org/t/p/w500/" + poster_path if poster_path else PLACEHOLDER_POSTER
    return full_path, movie_overview

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters_overview = []
    

    recommended_movie_names.append(movies.iloc[index].title)
    recommended_movie_posters_overview.append(fetch_poster(movies.iloc[index].movie_id))

    for i in distances[1:11]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters_overview.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names,recommended_movie_posters_overview


st.header('🎬 Movie Recommender System')

with open(PKL_DIR / "movie_list.pkl", "rb") as f:
    movies = pickle.load(f)
with open(PKL_DIR / "similarity.pkl", "rb") as f:
    similarity = pickle.load(f)

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown 🎥",
    movie_list
)

if st.button('Show Recommendation'):
    recommended_movie_names, recommended_movie_posters_overview = recommend(selected_movie)

    st.subheader("Selected Movie")

    selected_poster, selected_overview = recommended_movie_posters_overview[0]

    col1, col2 = st.columns([1, 2])  

    with col1:
        st.image(selected_poster, width=200)  

    with col2:
        st.markdown(f"**{recommended_movie_names[0]}**")  
        st.write(selected_overview)  


    st.markdown("<br><hr style='border:1px solid #ddd'><br>", unsafe_allow_html=True)

    st.markdown("<h2 style='text-align: center; color: #df2bf0;'>🍿 Movies You May Like 🎬</h2>", unsafe_allow_html=True)

    for i in range(1, len(recommended_movie_names), 5):  
        cols = st.columns(5)  
        for j in range(5):
            if i + j < len(recommended_movie_names):  
                with cols[j]:
                    movie_poster, _ = recommended_movie_posters_overview[i + j]
                    st.markdown(f"<h4 style='text-align: center; color : #d6a0db'>{recommended_movie_names[i + j]}</h4>", unsafe_allow_html=True)
                    st.image(movie_poster, width=180)


