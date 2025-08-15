# Elohab Akademi

Elektronik ve Haberleşme Mühendisliği öğrencileri için kapsamlı kaynak platformu. Akademi kurulu ama yardımlaşma için tasarlandı.

## 🎯 Proje Amacı

Elohab Akademi, Elektronik ve Haberleşme Mühendisliği öğrencilerinin akademik başarılarını artırmak, bilgi paylaşımını teşvik etmek ve mühendislik eğitiminde kaliteyi yükseltmek amacıyla geliştirilmiştir.

## ✨ Özellikler

### 🎓 Sınıf Bazlı Ders Programları
- 1. Sınıf: Temel mühendislik dersleri ve hazırlık programı
- 2. Sınıf: Elektronik temelleri ve devre analizi
- 3. Sınıf: Haberleşme teorisi ve proje geliştirme
- 4. Sınıf: Bitirme projesi ve uzmanlık dersleri

### 📚 Eğitim Kaynakları
- **Ders Notları**: Tüm sınıflar için detaylı ders notları
- **Çıkmış Sorular**: Geçmiş yıllarda çıkan sınav soruları ve çözümleri
- **Projeler**: Sınıf seviyelerine uygun proje örnekleri
- **Mentorluk**: Uzman mentorlar ile birebir görüşme

### 👥 Mentorlar
- **Bedirhan Durmuş**: Elektronik ve Haberleşme
- **Ömer Güzeller**: Matematik ve Fizik
- **Berkay Özçelikel**: Bilgisayar ve Programlama

### 🔐 Kullanıcı Sistemi
- Üye olma ve giriş yapma
- Kişiselleştirilmiş içerik
- Admin paneli ile platform yönetimi

## 🚀 Kurulum

### Gereksinimler
- Python 3.8+
- Flask
- SQLAlchemy

### Adımlar
1. Projeyi klonlayın:
```bash
git clone <repository-url>
cd ELOHAB-AKADEM-
```

2. Gerekli paketleri yükleyin:
```bash
pip install -r requirements.txt
```

3. Uygulamayı çalıştırın:
```bash
python app.py
```

4. Tarayıcınızda `http://localhost:5000` adresine gidin

## 🎨 Tasarım

Platform, modern ve kullanıcı dostu bir arayüze sahiptir:
- **Renk Teması**: Yeşil ve beyaz tonları
- **Responsive Design**: Mobil ve masaüstü uyumlu
- **Modern UI**: Bootstrap 5 ve Font Awesome ikonları
- **Kullanıcı Deneyimi**: Kolay navigasyon ve sezgisel tasarım

## 📁 Proje Yapısı

```
ELOHAB-AKADEM-/
├── app.py                 # Ana Flask uygulaması
├── dersler.txt           # Ders listesi
├── requirements.txt      # Python paketleri
├── README.md            # Proje dokümantasyonu
├── instance/
│   └── elohab.db       # SQLite veritabanı
└── templates/           # HTML şablonları
    ├── base.html        # Ana şablon
    ├── index.html       # Ana sayfa
    ├── about.html       # Hakkımızda
    ├── register.html    # Üye olma
    ├── login.html       # Giriş
    ├── grade.html       # Sınıf sayfaları
    ├── notes.html       # Ders notları
    ├── questions.html   # Çıkmış sorular
    ├── projects.html    # Projeler
    ├── mentorship.html  # Mentorluk
    ├── admin_login.html # Admin girişi
    └── admin_dashboard.html # Admin paneli
```

## 🔧 Teknik Detaylar

### Backend
- **Framework**: Flask
- **Veritabanı**: SQLite (SQLAlchemy ORM)
- **Kimlik Doğrulama**: Session-based authentication
- **Şifre Güvenliği**: Werkzeug password hashing

### Frontend
- **CSS Framework**: Bootstrap 5
- **İkonlar**: Font Awesome 6
- **Responsive**: Mobile-first design
- **JavaScript**: Minimal, Bootstrap bundle

### Veritabanı Modelleri
- **User**: Kullanıcı bilgileri ve yetkileri
- **Course**: Ders bilgileri ve sınıf seviyeleri
- **Note**: Ders notları ve içerikleri
- **Question**: Çıkmış sorular ve çözümleri
- **Project**: Proje örnekleri
- **Mentorship**: Mentor bilgileri

## 👨‍💻 Admin Paneli

Admin kullanıcıları şu işlemleri yapabilir:
- Kullanıcı yönetimi (görüntüleme, silme)
- Ders ekleme ve silme
- Platform istatistiklerini görüntüleme
- İçerik yönetimi

**Varsayılan Admin Bilgileri:**
- Kullanıcı Adı: `admin`
- Şifre: `admin123`

## 🌟 Öne Çıkan Özellikler

1. **Sınıf Bazlı Navigasyon**: Her sınıf için özel ders programları
2. **Akıllı Filtreleme**: Ders notları ve soruları derse göre filtreleme
3. **Responsive Tasarım**: Tüm cihazlarda mükemmel görünüm
4. **Güvenli Kimlik Doğrulama**: Şifre hashleme ve session yönetimi
5. **Admin Yönetimi**: Kapsamlı platform yönetim araçları

## 🤝 Katkıda Bulunma

Projeye katkıda bulunmak için:
1. Projeyi fork edin
2. Feature branch oluşturun (`git checkout -b feature/AmazingFeature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add some AmazingFeature'`)
4. Branch'inizi push edin (`git push origin feature/AmazingFeature`)
5. Pull Request oluşturun

## 📞 İletişim

- **Genel İletişim**: mentorluk@elohab.edu.tr
- **Mentorlar**: 
  - Bedirhan Durmuş: bedirhan.durmus@elohab.edu.tr
  - Ömer Güzeller: omer.guzeller@elohab.edu.tr
  - Berkay Özçelikel: berkay.ozcelikel@elohab.edu.tr

## 📄 Lisans

Bu proje eğitim amaçlı geliştirilmiştir. Akademi kurulu ama yardımlaşma için tasarlandı.

## 🙏 Teşekkürler

- Flask geliştiricileri
- Bootstrap ekibi
- Font Awesome ekibi
- Tüm katkıda bulunanlara

---

**Elohab Akademi** - Elektronik ve Haberleşme Mühendisliği öğrencileri için kapsamlı kaynak platformu 🚀 