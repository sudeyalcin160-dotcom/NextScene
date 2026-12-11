
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import MultiLabelBinarizer

# Proje klasörünün konumu
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def process_data():

    # 1. Veri setlerini oku
    movies = pd.read_csv(DATA_DIR / "movies.csv")
    ratings = pd.read_csv(DATA_DIR / "ratings.csv")

    print("Başlangıç film sayısı:", len(movies))
    print("Puanlama sayısı:", len(ratings))

    # 2. Film yılını ayır
    movies["year"] = movies["title"].str.extract(
        r"\((\d{4})\)\s*$"
    )

    # 3. Film adını ayır
    movies["name"] = movies["title"].str.replace(
        r"\s*\(\d{4}\)\s*$", "", regex=True
    ).str.strip()

    # 4. Eksik verileri temizle
    movies = movies.dropna(
        subset=["movieId", "name", "year", "genres"]
    )

    movies = movies[movies["name"] != ""]

    movies = movies[movies["genres"].str.strip() != ""]

    movies = movies[
        movies["genres"] != "(no genres listed)"
    ]

    # 5. Tekrar eden filmleri temizle
    movies = movies.drop_duplicates(
        subset=["movieId"]
    )

    # 6. Veri tipini ve indeksleri düzenle
    movies["year"] = movies["year"].astype(int)
    movies = movies.reset_index(drop=True)

    # 7. Film türlerini listeye çevir
    movies["genre_list"] = movies["genres"].str.split("|")

    # 8. Türleri sayısallaştır
    mlb = MultiLabelBinarizer()

    genre_matrix = mlb.fit_transform(
        movies["genre_list"]
    )

    # 9. Tür matrisini DataFrame'e dönüştür
    genre_df = pd.DataFrame(
        genre_matrix,
        columns=mlb.classes_
    )

    genre_df = genre_df.add_prefix("genre_")

    # 10. Tabloları birleştir
    movies_processed = pd.concat(
        [movies, genre_df], axis=1
    )

    # 11. İşlenmiş verileri kaydet
    movies_processed.to_pickle(
        DATA_DIR / "movies_processed.pkl"
    )

    print("Temizlenmiş film sayısı:", len(movies_processed))
    print("Tür sayısı:", len(mlb.classes_))
    print("Veri işleme tamamlandı!")

    return movies_processed


if __name__ == "__main__":
    process_data()
