
# EduAnalytics - Öğrenci Başarı Analiz Sistemi

## Proje Hakkında

Bu uygulamayı veri bilimi dersi final projem kapsamında geliştirdim.
Projenin amacı öğrencilerin uyku süresi, ders çalışma süresi ve derse devam oranı gibi değişkenlerin akademik başarıyla ilişkisini incelemektir.
Uygulamada veri analizi, veri görselleştirme, istatistiksel analiz ve makine öğrenmesi yöntemlerini kullandım.

## Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |

| Python | Programlama dili |
| Streamlit | Kullanıcı arayüzü oluşturma |
| Pandas | Veri işleme ve analiz |
| NumPy | Sayısal işlemler ve veri oluşturma |
| Plotly | İnteraktif grafikler oluşturma |
| Scikit-learn | Makine öğrenmesi modeli geliştirme |

## Uygulamanın Özellikleri

### 1. Genel Bakış

Bu sayfada toplam öğrenci sayısı, not ortalaması, başarı oranı ve ortalama devam oranı gösterilmektedir.

Histogram grafiği ile başarı puanlarının dağılımı, halka grafik ile başarılı ve başarısız öğrencilerin oranları görüntülenmektedir.

<img width="1911" height="920" alt="image" src="https://github.com/user-attachments/assets/7ffb0ee6-c71d-4a28-8bdb-807961c6cc2a" />


### 2. Başarı Analizi

Bu bölümde uyku süresi, ders çalışma süresi ve devam oranı ayrı ayrı analiz edilebilmektedir.

Kullanıcı seçtiği değişkene göre başarı puanlarıyla olan ilişkiyi grafik üzerinde inceleyebilmektedir.

Korelasyon katsayısı ve korelasyon matrisi sayesinde değişkenler arasındaki ilişkiler değerlendirilmektedir.

<img width="1912" height="925" alt="image" src="https://github.com/user-attachments/assets/07a60cfc-0f92-4522-80b0-70855f8b9636" />
<img width="1908" height="912" alt="image" src="https://github.com/user-attachments/assets/17695105-0dfd-47d8-b4fe-70208e294709" />


### 3. Başarı Tahmini

Bu sayfada makine öğrenmesi algoritmalarından Linear Regression (Doğrusal Regresyon) kullanılmıştır.

Kullanıcının girdiği uyku süresi, ders çalışma süresi ve devam oranı bilgilerine göre tahmini başarı puanı hesaplanmaktadır.

Modelin performansı R² ve MAE değerleri ile gösterilmektedir.

<img width="1917" height="907" alt="image" src="https://github.com/user-attachments/assets/fcdc29f4-b777-4ca6-abe1-f9ed8acf9548" />


### 4. Öğrenci Verileri

Bu bölümde öğrencilere ait veriler tablo şeklinde görüntülenmektedir.

Öğrenciler başarı durumlarına göre filtrelenebilmekte ve listelenen veriler CSV formatında indirilebilmektedir.

<img width="1912" height="908" alt="image" src="https://github.com/user-attachments/assets/f5522ffb-1ada-4b55-8164-7dc45734039a" />


## Veri Seti

Projede NumPy kullanılarak oluşturulan 250 adet sentetik öğrenci verisi bulunmaktadır.

Veri setindeki değişkenler:

- Öğrenci numarası
- Uyku süresi
- Ders çalışma süresi
- Derse devam oranı
- Başarı puanı
- Başarı durumu

Başarı sınırı 60 puan olarak belirlenmiştir.

Veriler gerçek öğrencilere ait değildir ve eğitim amacıyla oluşturulmuştur.

## Makine Öğrenmesi Modeli

Başarı tahmini için doğrusal regresyon algoritması kullanılmıştır.

Verilerin %80'i modelin eğitilmesi, %20'si ise test edilmesi için ayrılmıştır.

Modelin performansını değerlendirmek için R² ve ortalama mutlak hata (MAE) kullanılmıştır.

Sentetik verilerle elde edilen sonuçlar gerçek öğrenci başarısını garanti etmez. Korelasyon tek başına neden-sonuç ilişkisini kanıtlamaz.

## Kurulum ve Çalıştırma

Gerekli kütüphanelerin yüklenmesi:

```bash
pip install -r requirements.txt
```

Uygulamanın çalıştırılması:

```bash
python -m streamlit run app.py
```

## Sonuç

Bu proje kapsamında veri oluşturma, veri analizi, grafiklerle görselleştirme, korelasyon hesaplama ve makine öğrenmesi ile tahmin işlemlerini bir araya getirerek interaktif bir öğrenci başarı analiz sistemi geliştirdim.

---

**Geliştirici:** Gözde

**Ders:** Veri Bilimi

**Proje Türü:** Final Projesi
