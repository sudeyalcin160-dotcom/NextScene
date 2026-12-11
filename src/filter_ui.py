import streamlit as st
import pandas as pd

def show_filters(movies):

    #Film türlerini oluştur
    genres = set()

    for genre_list in movies["genre_list"]:
        for genre in genre_list:
            genres.add(genre)

    genres = sorted(genres)

    #Tür seçimi
    selected_genre = st.selectbox(
        "Film türü",
        ["Tümü"] + genres,
        key = "selected_genre"
    )

    #Yapım yılı seçimi
    min_year = int(movies["year"].min())
    max_year = int(movies["year"].max())

    selected_year = st.slider(
        "Yapım Yılı",
        min_value = min_year,
        max_value = max_year,
        value = (min_year, max_year),
        key = "selected_year"
    )

    #Filmleri filtrele
    filtered_movies = movies.copy()

    if selected_genre != "Tümü":
        filtered_movies = filtered_movies[
            filtered_movies["genre_list"].apply(
                lambda genre_list: selected_genre in genre_list
            )
        ]

    filtered_movies = filtered_movies[
        (filtered_movies["year"] >= selected_year[0]) &
        (filtered_movies["year"] <= selected_year[1])
    ]

    st.caption(
        f"Seçilen tür: {st.session_state.selected_genre} | "
        f"Yıl aralığı: {st.session_state.selected_year[0]} - "
        f"{st.session_state.selected_year[1]}"
    )

    if filtered_movies.empty:
        st.warning("Bu kriterlere uygun film bulunamadı.")
        
    return filtered_movies