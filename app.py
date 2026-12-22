import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

st.set_page_config(
    page_title="EduAnalytics",
    page_icon="📊",
    layout="wide"
)
st.markdown("""
<style>

    .stApp {
        background-color: #0f172a;
    }

    [data-testid="stHeader"] {
        background-color: #0f172a;
    }

    [data-testid="stSidebar"] {
        background-color: #111c30;
        border-right: 1px solid #334155;
    }

    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3 {
        color: #f8fafc !important;
    }

    [data-testid="stMetric"] {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 14px;
        padding: 22px;
    }

    [data-testid="stMetricValue"] {
        color: #a5b4fc;
        font-weight: 700;
    }

    [data-testid="stMetricLabel"] {
        color: #cbd5e1;
    }

    [data-testid="stPlotlyChart"] {
        background-color: #1e293b;
        border-radius: 14px;
        padding: 12px;
        border: 1px solid #334155;
    }

    .stButton > button {
        background-color: #6366f1;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 24px;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #4f46e5;
        color: white;
    }

    [data-testid="stSidebar"] label {
        padding: 6px;
    }

</style>
""", unsafe_allow_html=True)
# Örnek veri seti oluşturma
np.random.seed(42)

ogrenci_sayisi = 250

df = pd.DataFrame({
    "Öğrenci No": range(1001, 1001 + ogrenci_sayisi),
    "Uyku Süresi": np.random.uniform(4, 10, ogrenci_sayisi).round(1),
    "Çalışma Süresi": np.random.uniform(0, 6, ogrenci_sayisi).round(1),
    "Devam Oranı": np.random.randint(50, 101, ogrenci_sayisi)
})

df["Başarı Puanı"] = (
    10
    + df["Uyku Süresi"] * 2
    + df["Çalışma Süresi"] * 6
    + df["Devam Oranı"] * 0.4
    + np.random.normal(0, 7, ogrenci_sayisi)
).clip(0, 100).round(1)

df["Durum"] = np.where(
    df["Başarı Puanı"] >= 60,
    "Başarılı",
    "Başarısız"
)

# Makine öğrenmesi modeli
X = df[["Uyku Süresi", "Çalışma Süresi", "Devam Oranı"]]
y = df["Başarı Puanı"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

tahminler = model.predict(X_test)

mae = mean_absolute_error(y_test, tahminler)
r2 = r2_score(y_test, tahminler)

# Sol menü

st.sidebar.title("📊 EduAnalytics")

sayfa = st.sidebar.radio(
    "Menü",
    [
        "Genel Bakış",
        "Başarı Analizi",
        "Başarı Tahmini",
        "Öğrenci Verileri"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Veri Bilimi Final Projesi")

# GENEL BAKIŞ
if sayfa == "Genel Bakış":

    st.title("Öğrenci Başarı Analiz Sistemi")
    st.caption("Öğrenci performansına genel bakış")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Öğrenci Sayısı", len(df))

    col2.metric(
        "Not Ortalaması",
        f'{df["Başarı Puanı"].mean():.1f}'
    )

    col3.metric(
        "Başarı Oranı",
        f'{(df["Durum"] == "Başarılı").mean() * 100:.1f}%'
    )

    col4.metric(
        "Ortalama Devam",
        f'{df["Devam Oranı"].mean():.1f}%'
    )

    st.divider()

    sol, sag = st.columns(2)

    with sol:
        fig = px.histogram(
            df,
            x="Başarı Puanı",
            nbins=15,
            title="Başarı Puanı Dağılımı",
            color_discrete_sequence=["#6366F1"]
        )

        st.plotly_chart(fig, use_container_width=True)

    with sag:
        fig = px.pie(
            df,
            names="Durum",
            hole=0.55,
            title="Başarı Durumları",
            color="Durum",
            color_discrete_map={
                "Başarılı": "#10B981",
                "Başarısız": "#EF4444"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Bu uygulamada analiz amacıyla oluşturulmuş "
        "250 adet sentetik öğrenci verisi kullanılmaktadır."
    )

# BAŞARI ANALİZİ
elif sayfa == "Başarı Analizi":

    st.title("Başarı Faktörleri Analizi")

    faktor = st.selectbox(
        "Analiz etmek istediğiniz faktörü seçin",
        ["Uyku Süresi", "Çalışma Süresi", "Devam Oranı"]
    )

    fig = px.scatter(
        df,
        x=faktor,
        y="Başarı Puanı",
        color="Durum",
        hover_data=["Öğrenci No"],
        title=f"{faktor} ve Öğrenci Başarısı",
        color_discrete_map={
            "Başarılı": "#10B981",
            "Başarısız": "#EF4444"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

    korelasyon = df[faktor].corr(df["Başarı Puanı"])

    st.metric("Korelasyon Katsayısı", f"{korelasyon:.2f}")

    if korelasyon > 0.5:
        st.success(
            "Değişkenler arasında belirgin pozitif ilişki bulunmaktadır."
        )
    elif korelasyon > 0:
        st.info(
            "Değişkenler arasında pozitif ilişki bulunmaktadır."
        )
    else:
        st.info("Pozitif ilişki tespit edilmemiştir.")

    st.subheader("Korelasyon Matrisi")

    korelasyon_matrisi = df[
        [
            "Uyku Süresi",
            "Çalışma Süresi",
            "Devam Oranı",
            "Başarı Puanı"
        ]
    ].corr()

    fig = px.imshow(
        korelasyon_matrisi,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Korelasyon, iki değişken arasındaki ilişkiyi gösterir; "
        "tek başına neden-sonuç ilişkisini kanıtlamaz."
    )

# BAŞARI TAHMİNİ
elif sayfa == "Başarı Tahmini":

    st.title("Öğrenci Başarı Tahmini")

    st.write(
        "Öğrenci bilgilerini girerek doğrusal regresyon "
        "modeliyle tahmini başarı puanını hesaplayın."
    )

    uyku = st.slider(
        "Günlük Uyku Süresi (Saat)",
        4.0, 10.0, 7.0, 0.5
    )

    calisma = st.slider(
        "Günlük Ders Çalışma Süresi (Saat)",
        0.0, 6.0, 3.0, 0.5
    )

    devam = st.slider(
        "Derse Devam Oranı (%)",
        50, 100, 80
    )

    if st.button("Başarı Puanını Hesapla", type="primary"):

        yeni_veri = pd.DataFrame({
            "Uyku Süresi": [uyku],
            "Çalışma Süresi": [calisma],
            "Devam Oranı": [devam]
        })

        sonuc = float(
            np.clip(model.predict(yeni_veri)[0], 0, 100)
        )

        st.metric(
            "Tahmini Başarı Puanı",
            f"{sonuc:.1f}/100"
        )

        st.progress(int(sonuc))

        if sonuc >= 60:
            st.success("Tahmini durum: Başarılı")
        else:
            st.warning("Tahmini durum: Başarısız")

    st.divider()

    st.subheader("Model Performansı")

    col1, col2 = st.columns(2)

    col1.metric("R² Skoru", f"{r2:.2f}")
    col2.metric("Ortalama Mutlak Hata", f"{mae:.2f}")

    st.caption(
        "Model sentetik veriler üzerinde eğitilmiştir. "
        "Gerçek öğrenci başarısını garanti etmez."
    )

# ÖĞRENCİ VERİLERİ
elif sayfa == "Öğrenci Verileri":

    st.title("Öğrenci Veri Seti")

    filtre = st.selectbox(
        "Başarı Durumu",
        ["Tümü", "Başarılı", "Başarısız"]
    )

    if filtre == "Tümü":
        sonuc_df = df
    else:
        sonuc_df = df[df["Durum"] == filtre]

    st.metric("Listelenen Öğrenci", len(sonuc_df))

    st.dataframe(
        sonuc_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="Verileri CSV Olarak İndir",
        data=sonuc_df.to_csv(index=False).encode("utf-8-sig"),
        file_name="ogrenci_verileri.csv",
        mime="text/csv"
    )