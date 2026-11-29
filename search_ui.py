
import streamlit as st
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


# Örnek film butonuna basıldığında çalışır
def film_sec(movie_id):
    st.session_state["movie_search"] = movie_id


# Film arama arayüzü
def render_search(movies):

    st.header("Film Arama")

    st.write("Sevdiğiniz bir filmi arayın veya seçin.")

    # Örnek filmler
    ornek_filmler = [
        "Interstellar (2014)",
        "Inception (2010)",
        "Toy Story (1995)"
    ]

    st.write("Örnek filmler:")

    sutunlar = st.columns(3)

    for i, title in enumerate(ornek_filmler):

        sonuc = movies[movies["title"] == title]

        if not sonuc.empty:

            movie_id = int(sonuc.iloc[0]["movieId"])

            sutunlar[i].button(
                title,
                on_click=film_sec,
                args=(movie_id,)
            )

    # Film ID'leri ile isimlerini eşleştir
    film_isimleri = {}

    tekrarlar = movies["title"].duplicated(keep=False)

    for index, film in movies.iterrows():

        isim = film["title"]

        if tekrarlar.loc[index]:
            isim = f"{isim} [ID: {film['movieId']}]"

        film_isimleri[int(film["movieId"])] = isim

    # Aranabilir film seçim kutusu
    secilen_id = st.selectbox(
        "Film adı giriniz:",
        options=list(film_isimleri.keys()),
        format_func=lambda mid: film_isimleri[mid],
        index=None,
        placeholder="Bir film arayın...",
        key="movie_search"
    )

    # Henüz film seçilmediyse
    if secilen_id is None:
        st.info("Lütfen bir film seçiniz.")
        return None

    # Seçilen filmin bilgilerini bul
    film = movies[
        movies["movieId"] == secilen_id
    ].iloc[0]

    st.divider()

    st.subheader("Seçilen Film")

    st.success(film["name"])

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Yapım Yılı", int(film["year"]))

    with col2:
        st.write("Film Türleri")
        st.write(film["genres"].replace("|", ", "))

    # Diğer ekip üyeleri için film bilgilerini döndür
    return film.to_dict()


# Arayüzü tek başına test etmek için
if __name__ == "__main__":

    st.set_page_config(
        page_title="NextScene",
        page_icon="🎬"
    )

    st.title("🎬 NextScene")

    movies = pd.read_pickle(
        BASE_DIR / "data" / "movies_processed.pkl"
    )

    render_search(movies)
