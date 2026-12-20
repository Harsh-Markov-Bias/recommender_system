# 🎬 Movie Recommender System

A content-based movie recommender built on the TMDB 5000 dataset. Pick a movie and the app suggests 10 similar titles, with posters and plot summaries fetched live from the TMDB API.

**Live demo:** https://recommender-system-tmdb-v2.onrender.com/

## How it works

1. **Data** – [TMDB 5000 Movies](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) (movies + credits, ~4,800 titles after cleaning).
2. **Feature engineering** – for each movie, build a single text "tag" profile from its overview, genres, keywords, top 3 cast members and director. Multi-word names are collapsed (e.g. `ScienceFiction`, `SamWorthington`) so they behave as single tokens.
3. **Vectorisation** – bag-of-words with scikit-learn `CountVectorizer` (5,000 features, English stop words removed).
4. **Similarity** – pairwise cosine similarity between all movie vectors; recommendations are the nearest neighbours of the selected movie.
5. **App** – a Streamlit front end loads the precomputed model (`pkl/`) and calls the TMDB API for posters and overviews.

## Tech stack

Python · pandas · NumPy · scikit-learn · Streamlit · TMDB API · Render (deployment)

## Project structure

```
recommender_system/
├── notebooks/notebook_tmdb.ipynb   # EDA, feature engineering, model building
├── src/app.py                      # Streamlit app
├── pkl/                            # precomputed movie list + similarity matrix (Git LFS)
├── data/                           # TMDB CSVs (downloaded from Kaggle, not committed)
└── requirements.txt
```

## Run locally

```bash
git clone https://github.com/Harsh-Markov-Bias/recommender_system.git
cd recommender_system
git lfs pull                      # fetch the .pkl model files
pip install -r requirements.txt
```

Get a free API key from [TMDB](https://www.themoviedb.org/settings/api), then either:

```bash
export TMDB_API_KEY=your_key_here
```

or copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key there.

```bash
streamlit run src/app.py
```

To rebuild the model, download the dataset into `data/` and run the notebook in `notebooks/`.

## Possible improvements

- Compare `TfidfVectorizer` against `CountVectorizer`
- Cache TMDB responses to cut repeated API calls
- Add collaborative filtering using user ratings
