import pandas as pd
import joblib
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent / "src"))

from recommender import get_recommendations

def test_movies_data():
    movies = pd.read_pickle("movies_processed.pkl")

    assert isinstance(movies, pd.DataFrame)
    assert not movies.empty


def test_movies_have_required_columns():
    movies = pd.read_pickle("movies_processed.pkl")

    assert "name" in movies.columns
    assert "year" in movies.columns
    assert "genres" in movies.columns


def test_knn_model():
    model = joblib.load("src/models/knn_model.pkl")

    assert model is not None


def test_movie_year_filtering():
    movies = pd.read_pickle("movies_processed.pkl")

    min_year = int(movies["year"].min())
    max_year = int(movies["year"].max())

    filtered_movies = movies[
        (movies["year"] >= min_year) &
        (movies["year"] <= max_year)
    ]

    assert not filtered_movies.empty
    assert filtered_movies["year"].min() >= min_year
    assert filtered_movies["year"].max() <= max_year


def test_empty_year_filter():
    movies = pd.read_pickle("movies_processed.pkl")

    filtered_movies = movies[
        (movies["year"] == 9999)
    ]

    assert filtered_movies.empty


def test_recommendations():
    movies = pd.read_pickle("movies_processed.pkl")
    bundle = joblib.load("src/models/knn_model.pkl")

    movie_title = movies.iloc[0]["title"]

    recommendations = get_recommendations(
        movie_title = movie_title,
        df = movies,
        bundle = bundle
    )

    assert not recommendations.empty
    assert "title" in recommendations.columns
    assert "similarity" in recommendations.columns
    assert len(recommendations) <= 5


def test_invalid_movie_recommendation():
    movies = pd.read_pickle("movies_processed.pkl")
    bundle = joblib.load("src/models/knn_model.pkl")

    recommendations = get_recommendations(
        movie_title = "Bu Film Kesinlikle Yok 9999",
        df = movies,
        bundle = bundle
    )

    assert recommendations.empty