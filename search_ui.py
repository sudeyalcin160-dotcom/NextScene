# ==========================================
# 1. GEREKLİ KÜTÜPHANELER
# ==========================================

import streamlit as st  # Web arayüzü oluşturmak için kullanılır.

import pandas as pd  # Film veri setini okumak ve düzenlemek için kullanılır.

from pathlib import Path  # Dosya yollarını oluşturmak için kullanılır.


BASE_DIR = Path(__file__).resolve().parent.parent
# search_ui.py dosyasının tam yolunu bulur.
# İki üst klasöre çıkarak NextScene ana klasörüne ulaşır.


# ==========================================
# 2. FİLM SEÇME FONKSİYONU
# ==========================================

def film_sec(movie_id):
    # Butona basıldığında çağrılacak fonksiyondur.
    # movie_id parametresi seçilecek filmin ID'sini tutar.

    st.session_state["movie_search"] = movie_id
    # Seçilen film ID'sini uygulamanın hafızasına kaydeder.
    # Film seçim kutusundaki seçimin değişmesini sağlar.


# ==========================================
# 3. FİLM ARAMA ARAYÜZÜ FONKSİYONU
# ==========================================

def render_search(movies):
    # Film arama ekranını oluşturan fonksiyondur.
    # movies parametresi işlenmiş film DataFrame'ini alır.


    st.header("Film Arama")
    # Sayfada bölüm başlığı oluşturur.


    st.write("Sevdiğiniz bir filmi arayın veya seçin.")
    # Kullanıcıya açıklama metni gösterir.


    # ==========================================
    # 4. ÖRNEK FİLMLERİ BELİRLEME
    # ==========================================

    ornek_filmler = [
        "Interstellar (2014)",
        "Inception (2010)",
        "Toy Story (1995)"
    ]
    # Hızlı seçim butonlarında kullanılacak film isimlerini
    # bir Python listesinde saklar.


    st.write("Örnek filmler:")
    # Ekrana örnek filmler yazısını ekler.


    sutunlar = st.columns(3)
    # Web sayfasını yan yana üç sütuna ayırır.
    # Her sütuna bir örnek film butonu yerleştirilecektir.


    # ==========================================
    # 5. ÖRNEK FİLM BUTONLARINI OLUŞTURMA
    # ==========================================

    for i, title in enumerate(ornek_filmler):
        # Örnek filmler listesindeki bütün elemanları dolaşır.
        # enumerate(): Hem indeks numarasını hem değeri verir.
        # i: Filmin listedeki indeks numarası.
        # title: Filmin adı ve yapım yılı.
        #
        # 1. döngü: i=0, title="Interstellar (2014)"
        # 2. döngü: i=1, title="Inception (2010)"
        # 3. döngü: i=2, title="Toy Story (1995)"


        sonuc = movies[movies["title"] == title]
        # Örnek filmin veri setinde bulunup bulunmadığını arar.
        # Film bulunursa ilgili satırı sonuc değişkenine atar.


        if not sonuc.empty:
            # empty: DataFrame'in boş olup olmadığını kontrol eder.
            # Boşsa True, doluysa False verir.
            # not kullanarak koşulu tersine çeviriyoruz.
            # Film bulunmuşsa bu if bloğu çalışır.


            movie_id = int(sonuc.iloc[0]["movieId"])
            # iloc[0]: Bulunan ilk filmin satırını alır.
            # ["movieId"]: Filmin ID numarasını alır.
            # int(): ID değerini Python tam sayısına dönüştürür.


            sutunlar[i].button(
                title,              # Butonun üzerinde yazacak film adı
                on_click=film_sec,  # Butona basılınca çalışacak fonksiyon
                args=(movie_id,)    # Fonksiyona gönderilecek film ID'si
            )
            # sutunlar[i]: Butonun hangi sütuna ekleneceğini belirler.
            # Her film için farklı sütunda bir buton oluşturur.
            # Butona basıldığında film_sec fonksiyonunu çağırır.


    # ==========================================
    # 6. FİLM ID'LERİ VE İSİMLERİNİ EŞLEŞTİRME
    # ==========================================

    film_isimleri = {}
    # Boş bir dictionary (sözlük) oluşturur.
    # Filmlerin ID numaraları ile isimlerini eşleştireceğiz.
    #
    # Örnek:
    # {
    #     1: "Toy Story (1995)",
    #     2: "Jumanji (1995)"
    # }


    tekrarlar = movies["title"].duplicated(keep=False)
    # title sütununda tekrar eden film isimlerini kontrol eder.
    # duplicated(): Tekrar eden değerler için True verir.
    # keep=False: Tekrar eden isimlerin bütün örneklerini
    # True olarak işaretler.


    for index, film in movies.iterrows():
        # Film tablosundaki bütün satırları dolaşır.
        # iterrows(): Her satırın indeksini ve verilerini verir.
        # index: Satırın indeks numarası.
        # film: İlgili filmin bilgilerini içeren Series.


        isim = film["title"]
        # Filmin title sütunundaki adını alır.
        # Örnek: "Toy Story (1995)"


        if tekrarlar.loc[index]:
            # İlgili filmin adının veri setinde tekrar edip
            # etmediğini kontrol eder.
            # True ise bu if bloğu çalışır.


            isim = f"{isim} [ID: {film['movieId']}]"
            # Film adının sonuna ID numarasını ekler.
            # f-string: Değişkenleri metin içine yerleştirir.
            # Aynı isimli filmlerin birbirinden ayırt
            # edilmesini sağlar.


        film_isimleri[int(film["movieId"])] = isim
        # Filmin ID numarasını sözlüğün key (anahtar) kısmına,
        # film ismini value (değer) kısmına kaydeder.
        #
        # Örnek:
        # film_isimleri[1] = "Toy Story (1995)"


    # ==========================================
    # 7. FİLM ARAMA KUTUSUNU OLUŞTURMA
    # ==========================================

    secilen_id = st.selectbox(

        "Film adı giriniz:",
        # Seçim kutusunun üzerinde gösterilecek yazı.

        options=list(film_isimleri.keys()),
        # keys(): Sözlükteki bütün film ID'lerini alır.
        # list(): ID değerlerini listeye dönüştürür.
        # Örnek: [1, 2, 3, 4, ...]

        format_func=lambda mid: film_isimleri[mid],
        # ID numaraları yerine ekranda film isimlerini gösterir.
        # lambda: Kısa ve isimsiz bir fonksiyondur.
        # mid: Streamlit tarafından gönderilen film ID'si.
        # film_isimleri[mid]: ID'nin karşılık geldiği film adı.

        index=None,
        # Başlangıçta hiçbir filmin seçili olmamasını sağlar.

        placeholder="Bir film arayın...",
        # Kullanıcı henüz film seçmediğinde kutuda görünen yazı.

        key="movie_search"
        # Seçim kutusuna benzersiz bir anahtar verir.
        # st.session_state üzerinden bu kutuya ulaşabiliriz.
    )
    # Kullanıcının seçtiği filmin ID numarasını
    # secilen_id değişkenine kaydeder.


    # ==========================================
    # 8. FİLM SEÇİLİP SEÇİLMEDİĞİNİ KONTROL ETME
    # ==========================================

    if secilen_id is None:
        # None: Henüz bir değer seçilmediğini ifade eder.
        # Kullanıcı film seçmemişse bu blok çalışır.


        st.info("Lütfen bir film seçiniz.")
        # Ekrana bilgilendirme mesajı gösterir.


        return None
        # Fonksiyonu burada sonlandırır.
        # Henüz seçilmiş bir film olmadığı için None döndürür.
        # Aşağıdaki film bilgisi kodlarının çalışmasını engeller.


    # ==========================================
    # 9. SEÇİLEN FİLMİN BİLGİLERİNİ BULMA
    # ==========================================

    film = movies[
        movies["movieId"] == secilen_id
    ].iloc[0]
    # movieId sütunundaki değerleri seçilen ID ile karşılaştırır.
    # ID değerleri eşleşen filmin satırını getirir.
    # iloc[0]: Eşleşen ilk satırı Series olarak alır.
    # Filmin bütün bilgilerini film değişkenine atar.


    st.divider()
    # Web sayfasına yatay ayırıcı çizgi ekler.


    st.subheader("Seçilen Film")
    # Film bilgilerinin gösterileceği bölümün alt başlığını ekler.


    st.success(film["name"])
    # Seçilen filmin adını yeşil renkli bir mesaj kutusunda gösterir.


    # ==========================================
    # 10. FİLM BİLGİLERİNİ EKRANDA GÖSTERME
    # ==========================================

    col1, col2 = st.columns(2)
    # Web sayfasını yan yana iki sütuna ayırır.
    # col1: Sol sütun.
    # col2: Sağ sütun.


    with col1:
        # Bu girintinin içerisindeki arayüz bileşenlerinin
        # birinci sütunda gösterilmesini sağlar.


        st.metric("Yapım Yılı", int(film["year"]))
        # Yapım Yılı başlığı altında filmin yılını
        # büyük ve belirgin bir şekilde gösterir.


    with col2:
        # Bu girintinin içerisindeki arayüz bileşenlerini
        # ikinci sütunda gösterir.


        st.write("Film Türleri")
        # Film türleri bölümünün başlığını yazar.


        st.write(film["genres"].replace("|", ", "))
        # Seçilen filmin genres sütunundaki türlerini alır.
        # replace(): | karakterlerini virgül ile değiştirir.
        #
        # Önce: "Action|Drama|Sci-Fi"
        # Sonra: "Action, Drama, Sci-Fi"
        #
        # Film türlerinin daha okunaklı görünmesini sağlar.


    # ==========================================
    # 11. SEÇİLEN FİLMİN BİLGİLERİNİ DÖNDÜRME
    # ==========================================

    return film.to_dict()
    # to_dict(): Film bilgilerini Python sözlüğüne dönüştürür.
    # return: Sözlüğü fonksiyonun çağrıldığı yere gönderir.
    #
    # Böylece diğer ekip üyeleri seçilen filmin bilgilerini
    # kendi modüllerinde kullanabilir.


# ==========================================
# 12. UYGULAMAYI ÇALIŞTIRMA
# ==========================================

if __name__ == "__main__":
    # Bu Python dosyası doğrudan çalıştırıldığında
    # aşağıdaki kodların çalışmasını sağlar.
    # Başka bir Python dosyasından import edildiğinde
    # bu blok otomatik olarak çalışmaz.


    st.set_page_config(
        page_title="NextScene",  # Tarayıcı sekmesinde görünen başlık
        page_icon="🎬"           # Tarayıcı sekmesinde görünen simge
    )
    # Web sayfasının temel ayarlarını belirler.


    st.title("🎬 NextScene")
    # Web sayfasının ana başlığını oluşturur.


    movies = pd.read_pickle(
        BASE_DIR / "data" / "movies_processed.pkl"
    )
    # Google Colab'da oluşturduğumuz işlenmiş veri setini okur.
    # Film DataFrame'ini movies değişkenine kaydeder.


    render_search(movies)
    # Film arama fonksiyonunu çağırır.
    # Okuduğumuz film tablosunu fonksiyona parametre olarak gönderir.
    # Film arama arayüzünün oluşturulmasını sağlar.