import base64
import streamlit as st
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CURRENT_DIR = Path(__file__).resolve().parent


def arka_plan_base64():
    uzantilar = {".jpg", ".jpeg", ".png", ".webp"}
    aranacak_klasorler = [
        BASE_DIR / "assets",
        CURRENT_DIR / "assets",
        BASE_DIR,
    ]

    secilen_dosya = None
    for klasor in aranacak_klasorler:
        if klasor.exists():
            for oncelik in ["bg", "bg1", "3 Tips for Better AI Character Consistency"]:
                for uz in uzantilar:
                    aday = klasor / f"{oncelik}{uz}"
                    if aday.exists():
                        secilen_dosya = aday
                        break
                if secilen_dosya:
                    break

            if not secilen_dosya:
                for dosya in sorted(klasor.iterdir()):
                    if dosya.is_file() and dosya.suffix.lower() in uzantilar:
                        secilen_dosya = dosya
                        break
        if secilen_dosya:
            break

    if not secilen_dosya:
        return None

    uzanti = secilen_dosya.suffix.lower()
    mime = "image/png" if uzanti == ".png" else "image/jpeg"
    veri = base64.b64encode(secilen_dosya.read_bytes()).decode("utf-8")
    return f"data:{mime};base64,{veri}"


# Özel tasarım ve sinema temalı CSS stilleri
def stil_uygula():
    bg_uri = arka_plan_base64()

    if bg_uri:
        arka_plan_stili = f"""
            background-image:
                linear-gradient(
                    135deg,
                    rgba(6, 17, 44, 0.54) 0%,
                    rgba(14, 38, 86, 0.48) 50%,
                    rgba(8, 22, 58, 0.56) 100%
                ),
                url("{bg_uri}") !important;
            background-size: 100% 100% !important;
            background-position: center center !important;
            background-repeat: no-repeat !important;
            background-attachment: fixed !important;
        """
    else:
        arka_plan_stili = """
            background: linear-gradient(
                135deg,
                rgba(6, 17, 44, 0.90) 0%,
                rgba(14, 38, 86, 0.85) 50%,
                rgba(8, 22, 58, 0.92) 100%
            ) !important;
        """

    st.markdown(
        f"""<style>
.stApp, [data-testid="stAppViewContainer"] {{
    {arka_plan_stili}
    color: #F0F6FF !important;
}}

[data-testid="stMain"], [data-testid="stAppViewBlockContainer"] {{
    background: transparent !important;
}}

/* Üst barı yarı saydam lacivert yap */
[data-testid="stHeader"] {{
    background: rgba(6, 17, 44, 0.35) !important;
    backdrop-filter: blur(8px);
}}

/* Başlıklar ve genel metinlerin okunabilirliği */
h1, h2, h3, p, label, .stMarkdown {{
    color: #F0F6FF !important;
}}

h1 {{
    text-shadow: 0 4px 18px rgba(0, 180, 255, 0.45);
    letter-spacing: 0.5px;
}}

/* ================= DEĞİŞTİRİLEN KISIM: KOYU LACİVERT BUTONLAR ================= */
.stButton > button {{
    background: #0F295C !important;
    color: #FFFFFF !important;
    border: 2px solid rgba(96, 165, 250, 0.75) !important;
    border-radius: 999px !important;
    padding: 0.65rem 1.4rem !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 0.3px;
    box-shadow: 0 6px 20px rgba(6, 17, 44, 0.65) !important;
    transition: all 0.25s ease-in-out;
}}

.stButton > button p {{
    color: #FFFFFF !important;
    font-weight: 700 !important;
}}

.stButton > button:hover {{
    background: #173A7A !important;
    border-color: #93C5FD !important;
    transform: translateY(-3px) scale(1.03);
    box-shadow: 0 10px 26px rgba(15, 41, 92, 0.75) !important;
}}

.stButton > button:active {{
    transform: translateY(0px) scale(0.98);
}}
/* ============================================================================ */

/* "Film adı giriniz" yazısı ve arama kutusu */
[data-testid="stSelectbox"] label p {{
    font-size: 1.35rem !important;
    font-weight: 700 !important;
    color: #7DD3FC !important;
    margin-bottom: 0.4rem !important;
}}

[data-baseweb="select"] > div {{
    background-color: rgba(12, 31, 74, 0.88) !important;
    border: 2px solid rgba(56, 189, 248, 0.75) !important;
    border-radius: 16px !important;
    min-height: 58px !important;
    font-size: 1.15rem !important;
    padding: 0.3rem 0.6rem !important;
    color: #FFFFFF !important;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.35);
}}

[data-baseweb="select"] input,
[data-baseweb="select"] span {{
    font-size: 1.12rem !important;
}}

/* "Seçilen Film" kutusu */
.secilen-baslik {{
    font-size: 0.9rem !important;
    font-weight: 600;
    color: #93C5FD !important;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-bottom: 0.35rem;
}}

.film-karti {{
    max-width: 430px;
    background: rgba(11, 29, 68, 0.82);
    border: 1.5px solid rgba(96, 165, 250, 0.45);
    border-radius: 12px;
    padding: 0.7rem 1rem;
    backdrop-filter: blur(8px);
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.4);
    margin-top: 0.25rem;
}}

.secilen-film-adi {{
    font-size: 0.98rem !important;
    font-weight: 700;
    color: #38BDF8 !important;
    margin: 0 0 0.25rem 0;
}}

.secilen-film-detay {{
    font-size: 0.82rem !important;
    color: #E2E8F0 !important;
    margin: 0.15rem 0;
}}
</style>""",
        unsafe_allow_html=True,
    )


# Örnek film butonuna basıldığında çalışır
def film_sec(movie_id):
    st.session_state["movie_search"] = movie_id


# Film arama arayüzü
def render_search(movies):
    stil_uygula()

    st.header("Film Arama")
    st.write("Sevdiğiniz bir filmi arayın veya aşağıdaki popüler filmlerden birini seçin.")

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
                f"🎬 {title}",
                on_click=film_sec,
                args=(movie_id,),
                use_container_width=True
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

    st.markdown('<div class="secilen-baslik">Seçilen Film</div>', unsafe_allow_html=True)

    st.markdown(
        f"""<div class="film-karti">
<div class="secilen-film-adi">🎥 {film["name"]}</div>
<p class="secilen-film-detay"><strong>📅 Yapım Yılı:</strong> {int(film["year"])}</p>
<p class="secilen-film-detay"><strong>🎭 Film Türleri:</strong> {film["genres"].replace("|", ", ")}</p>
</div>""",
        unsafe_allow_html=True,
    )

    # Film bilgilerini döndür
    return film.to_dict()


# Arayüzü tek başına test etmek için
if __name__ == "__main__":
    st.set_page_config(
        page_title="NextScene",
        page_icon="🎬",
        layout="centered"
    )

    st.title("🎬 NextScene")

    movies = pd.read_pickle(
        BASE_DIR / "data" / "movies_processed.pkl"
    )

    render_search(movies)