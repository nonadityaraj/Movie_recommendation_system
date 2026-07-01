# Movie Recommender System

A content-based movie recommendation web app built with **Streamlit**. Select a
movie and it suggests 5 similar movies based on their content (genres, keywords,
cast, crew, and overview).

## How it works

The recommender uses **content-based filtering**:

1. Movie metadata from the [TMDB 5000 dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)
   is combined into a single `tags` string per movie.
2. The tags are vectorized (bag-of-words / CountVectorizer) and compared using
   **cosine similarity**, producing a `similarity` matrix.
3. Given a selected movie, the app finds the rows with the highest similarity
   scores and returns the top 5 (excluding the movie itself).

The precomputed data is stored as pickle files so the app starts instantly:

- `movie.pkl` — a DataFrame with `movie_id`, `title`, and `tags`.
- `similarity.pkl` — the movie-to-movie cosine similarity matrix.

## Project structure

```
movie_recommending_system/
├── app.py                       # Streamlit web app
├── movie.pkl                    # Preprocessed movie data (DataFrame)
├── similarity.pkl               # Cosine similarity matrix
├── tmdb_5000_movies.csv         # Raw dataset
├── tmdb_5000_credits.csv        # Raw dataset
└── README.md
```

## Requirements

- Python 3.8+
- streamlit
- pandas

Install the dependencies:

```bash
pip install streamlit pandas
```

## Running the app

From the project directory:

```bash
streamlit run app.py
```

This opens the app in your browser (usually at http://localhost:8501). Pick a
movie from the dropdown and click **Recommend** to see 5 similar titles.

## Notes

- This version shows recommendation **titles only**. An earlier version fetched
  movie posters from the TMDB API, but that was removed because the TMDB API is
  often unreachable / blocked on some networks (e.g. certain ISPs in India),
  causing slow loads and missing images. The core recommendation logic is
  unaffected.
- The `.pkl` files are generated from the CSV datasets in a separate
  preprocessing/notebook step (data cleaning, tag building, vectorization, and
  cosine similarity computation).
