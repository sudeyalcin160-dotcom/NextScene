import streamlit as st
import pandas as pd
import sys
import joblib
from pathlib import Path

sys.path.append(str(Path(__file__).parent / "src"))
from filter_ui import show_filters
from recommender import get_recommendations

@st.cache_data
def load_movies():
    try:
        return pd.read_pickle(
            Path(__file__).parent / "movies_processed.pkl"
        )
    
    except FileNotFoundError:
        st.error("Film veri dosyası bulunamadı.")
    return pd.DataFrame()

@st.cache_resource
def load_knn_model():
    model_path = Path(__file__).parent / "src" / "models" / "knn_model.pkl"

    try:
        return joblib.load(model_path)
    except FileNotFoundError:
        st.error("KNN modeli bulunamadı.")
        return None


st.set_page_config(
    page_title = "NextScene",
    page_icon = "🎬",
    layout = "wide",
)

st.title("🎬 NextScene")
st.write("Film Keşfetme ve Öneri Sistemi")

st.sidebar.title("🎬 NextScene")

menu = st.sidebar.radio(
    "MENÜ",
    ["FİLM KEŞFET", "FİLM ÖNERİSİ"]
)

with st.spinner("Film verileri ve öneri modelleri yükleniyor..."):
    movies = load_movies()
    knn_model = load_knn_model()

if movies.empty:
    st.stop()

if knn_model is None:
    st.stop()


if menu == "FİLM KEŞFET":

    st.subheader("Film Keşfet")
    st.subheader("Film Filtreleme")

    filtered_movies = show_filters(movies)

    st.write(f"Filtrelenen film sayısı: {len(filtered_movies)}")
    
    if filtered_movies.empty:
        st.warning("Seçtiğiniz filtrelere uygun film bulunamadı.")
    else: 
        st.dataframe(
            filtered_movies[["title", "year", "genres"]]
    )

if menu == "FİLM ÖNERİSİ":


    st.subheader("Film Önerileri")

    movie_titles = movies["title"].tolist()

    selected_movie = st.selectbox(
        "Bir film seçin:",
        movie_titles
    )

    if st.button("Benzer Filmleri Bul"):

        recommendations = get_recommendations(
            movie_title=selected_movie,
            df=movies,
            bundle=knn_model
        )

        if recommendations.empty:
            st.warning("Bu film için öneri bulunamadı.")

        else:
            st.success("Öneriler Hazır!")

            st.subheader("🎬 Benzer Filmler")

            for i, row in recommendations.iterrows():

                similarity = float(row["similarity"])
                percentage = similarity * 100

                if i == 0:
                    st.info("⭐ En yüksek benzerliğe sahip film")

                st.write(f"### {i + 1}. {row['title']}")
                st.write(f"**Yapım Yılı:** {row['year']}")
                st.write(f"**Tür:** {row['genres']}")

                st.progress(
                    similarity,
                    text=f"Benzerlik: %{percentage:.0f}"
                )

                st.divider()