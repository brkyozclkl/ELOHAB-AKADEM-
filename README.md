# Elohab Bölümü Web Platformu

Elektrik-Elektronik Mühendisliği öğrencileri için kapsamlı kaynak platformu.

## Özellikler

- **1-4. Sınıf Ders Seçimleri**: Her sınıf için ayrı ders kategorileri
- **Ders Notları**: Detaylı ders notları ve açıklamalar
- **Çıkmış Sorular**: Geçmiş yıllarda çıkan sınav soruları ve çözümleri
- **Projeler**: Sınıf bazlı proje örnekleri ve açıklamaları
- **Mentorluk**: Uzman akademisyenlerden birebir mentorluk hizmeti
- **Admin Paneli**: İçerik yönetimi için admin girişi

## Kurulum

### Gereksinimler
- Python 3.7+
- pip

### Adımlar

1. **Projeyi klonlayın:**
```bash
git clone <repository-url>
cd elohab
```

2. **Sanal ortam oluşturun (opsiyonel):**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# veya
source venv/bin/activate  # Linux/Mac
```

3. **Bağımlılıkları yükleyin:**
```bash
pip install -r requirements.txt
```

4. **Uygulamayı çalıştırın:**
```bash
python app.py
```

5. **Tarayıcıda açın:**
```
http://localhost:5000
```

## Admin Girişi

Demo admin hesabı:
- **Kullanıcı Adı:** admin
- **Şifre:** admin123

## Veritabanı

Uygulama SQLite veritabanı kullanır ve ilk çalıştırmada otomatik olarak oluşturulur. Örnek veriler de otomatik olarak eklenir.

## Proje Yapısı

```
elohab/
├── app.py                 # Ana Flask uygulaması
├── requirements.txt       # Python bağımlılıkları
├── README.md             # Bu dosya
├── templates/            # HTML template dosyaları
│   ├── base.html         # Ana template
│   ├── index.html        # Ana sayfa
│   ├── grade.html        # Sınıf sayfası
│   ├── notes.html        # Ders notları
│   ├── questions.html    # Çıkmış sorular
│   ├── projects.html     # Projeler
│   ├── mentorship.html   # Mentorluk
│   ├── admin_login.html  # Admin girişi
│   └── admin_dashboard.html # Admin paneli
└── elohab.db            # SQLite veritabanı (otomatik oluşturulur)
```

## Teknolojiler

- **Backend:** Flask, SQLAlchemy
- **Frontend:** HTML5, CSS3, Bootstrap 5, Font Awesome
- **Veritabanı:** SQLite
- **Güvenlik:** Werkzeug password hashing

## Lisans

Bu proje eğitim amaçlı geliştirilmiştir.

## İletişim

Sorularınız için: mentorluk@elohab.edu.tr 