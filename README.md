# SkinAI — Yapay Zekâ Destekli Bilimsel Cilt Bakım Platformu

**SkinAI**, Python ve Flask kullanılarak geliştirilmiş; SQLite veritabanına sahip, **Google Gemini API** ile gerçek zamanlı Türkçe yapay zekâ bağlantısı kuran modern bir cilt bakım ve kozmetik içerik (INCI) analiz platformudur.

> **Önemli Bilgilendirme:** SkinAI yalnızca genel kozmetik bilgilendirme amaçlıdır. Tıbbi teşhis koymaz, hastalık tedavisi önermez ve dermatolog muayenesinin yerine geçmez.

---

## Özellikler

- **Ana Sayfa (`/`)**: SkinAI logosu, hoş geldiniz bölümü, hızlı yapay zekâ içerik analiz alanı, popüler cilt bakım yazıları ve en çok incelenen kozmetik bileşenler.
- **İçerik Analizi (`/analiz`)**: Ürün içerik listesini (INCI) yapıştırarak Google Gemini API ile:
  - Maddelerin tek tek açıklaması
  - Kozmetik kullanım amacı ve işlev etiketleri (nemlendirici, temizleyici, koruyucu, aktif bileşen vb.)
  - Bilinen birlikte kullanım / uyumluluk bilgileri
  - Bilimsel dayanağı olmayan iddiaları ayırt eden iddia kontrolü
  - Yerel SkinAI bileşen kütüphanesiyle otomatik bağlantı eşleştirmesi
  - Yazdırma / PDF ve özet kopyalama desteği
- **Yapay Zekâ Asistanı (`/asistan`)**: Google Gemini API üzerinden Türkçe cilt bakım soruları yanıtlama, isteğe bağlı cilt tipi/rutin odağı bağlamı, oturum içi sohbet geçmişi ve hızlı örnek sorular.
- **Cilt Bakım Blogu (`/blog`)**: Akne ve sivilce bakımı, kuru cilt, yağlı cilt, hassas cilt, güneş koruyucu kullanımı ve aktif bileşenler hakkında bilimsel kaynak çerçeveli 6 detaylı Türkçe makale, arama ve kategori filtreleri.
- **Bileşen Kütüphanesi (`/bilesenler`)**: Niacinamide, Hyaluronic Acid, Retinol, Salicylic Acid, Vitamin C dâhil **16 kozmetik bileşenin** etki mekanizması, konsantrasyon aralığı, uyumluluk ve dikkat notları; SQLite tabanlı canlı inceleme sayacı.
- **Güvenlik ve Gizlilik**:
  - Gemini API anahtarı yalnızca `.env` dosyasında ve Flask backend tarafında tutulur; HTML/JS dosyalarında asla yer almaz.
  - Kullanıcı girdileri uzunluk, tür ve yapı bakımından sunucuda doğrulanır.
  - Yapay zekâ uç noktalarında IP bazlı hız sınırlama (rate limiting) uygulanır (`429 Too Many Requests`).
  - Katı HTTP güvenlik başlıkları (`CSP`, `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`) aktiftir.
  - Kullanıcı soruları ve yapıştırılan içerik listeleri izinsiz olarak veritabanına kaydedilmez.
  - **Sahte yapay zekâ yanıtı yoktur**: API anahtarı eksik veya geçersizse açık ve anlaşılır Türkçe hata mesajı gösterilir.

---

## Proje Klasör Yapısı

```text
SkinAI/
├── app.py                  # Flask ana uygulaması (Spyder uyumlu)
├── config.py               # .env yükleme ve güvenlik/API ayarları
├── requirements.txt        # Python bağımlılıkları
├── .env                    # Gizli ortam değişkenleri (Git'e eklenmez)
├── .env.example            # Örnek ortam değişkenleri şablonu
├── .gitignore              # Gizli ve geçici dosya hariç tutma kuralları
├── README.md               # Kurulum ve çalıştırma kılavuzu
├── database/
│   ├── __init__.py
│   ├── db.py               # SQLite bağlantısı, şema ve sorgu fonksiyonları
│   ├── seed_data.py        # Bilimsel blog ve bileşen başlangıç verileri
│   └── skinai.db           # İlk çalıştırmada otomatik oluşturulur
├── services/
│   ├── __init__.py
│   ├── gemini_service.py   # Resmi google-genai SDK entegrasyonu
│   └── security.py         # Girdi doğrulama, gizli anahtar maskeleme ve rate limit
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── assistant.html
│   ├── analysis.html
│   ├── blog.html
│   ├── blog_detail.html
│   ├── ingredients.html
│   └── error.html
└── static/
    ├── css/
    │   └── style.css       # Açık krem, pastel pembe, beyaz ve yumuşak yeşil tema
    └── js/
        └── main.js         # XSS-güvenli etkileşim ve API istemcisi
```

---

## Kurulum

### 1. Google Gemini API Anahtarı Alma
1. [Google AI Studio](https://aistudio.google.com/apikey) adresine gidin.
2. **Create API key** düğmesiyle bir API anahtarı oluşturun.
3. `SkinAI/.env` dosyasını açın ve anahtarınızı ekleyin:

```env
GEMINI_API_KEY=AIza...buraya_gercek_anahtariniz
GEMINI_MODEL=gemini-3.8-flash
```

> **Güvenlik Uyarısı:** `.env` dosyasını veya API anahtarınızı ekran görüntüsüyle, e-postayla ya da GitHub gibi herkese açık depolarla asla paylaşmayın.

### 2. Gerekli Python Kütüphanelerini Yükleme

Proje klasöründe (`SkinAI/`) terminal / PowerShell açın:

```powershell
# İsteğe bağlı ama önerilen: sanal ortam oluşturma
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Bağımlılıkları yükleme
pip install -r requirements.txt
```

`requirements.txt` içeriği:
- `Flask` — Web sunucusu ve Jinja2 şablon motoru
- `google-genai` — Resmi Google Gemini API Python SDK'sı
- `python-dotenv` — `.env` dosyasından gizli ayarları okuma
- `pydantic` — Yapılandırılmış içerik analizi JSON şema doğrulaması

---

## Çalıştırma

### Seçenek A: Komut Satırından Çalıştırma
```powershell
cd SkinAI
python app.py
```

Ardından tarayıcınızda şu adresi açın:
- **http://127.0.0.1:5000**

### Seçenek B: Spyder 6 Üzerinden Çalıştırma
`app.py`, Spyder'ın IPython konsoluyla tam uyumlu olacak şekilde (`use_reloader=False` ve otomatik `BASE_DIR` tespitiyle) hazırlanmıştır.

1. Eğer `SkinAI\.venv` (veya ayrı bir Conda ortamı) oluşturduysanız, Spyder'da şu paketin kurulu olması gerekir:
   ```powershell
   pip install spyder-kernels
   ```
2. **Spyder** → **Tools (Araçlar)** → **Preferences (Tercihler)** → **Python interpreter** menüsüne gidin.
3. **Use the following Python interpreter** seçeneğini işaretleyip oluşturduğunuz ortamın `python.exe` yolunu seçin ve Spyder'ı yeniden başlatın (veya konsolu sıfırlayın).
4. **File → Open** ile `SkinAI/app.py` dosyasını açın.
5. **F5** tuşuna (veya yeşil **Run** düğmesine) basın.
6. IPython konsolunda şu çıktıyı göreceksiniz:
   ```text
   Adres          : http://127.0.0.1:5000
   Gemini API     : Hazır
   Çalışma Ortamı : Spyder / IPython
   ```
7. Tarayıcınızda **http://127.0.0.1:5000** adresini açın.
8. Sunucuyu durdurmak için IPython konsolundaki kırmızı **Stop** düğmesine (veya `Ctrl+C`) basın.

---

## Sık Karşılaşılan Sorunlar

- **"GEMINI_API_KEY henüz .env dosyasına eklenmemiş"** hatası: `SkinAI/.env` dosyasına geçerli anahtarınızı yazın ve `app.py` dosyasını yeniden başlatın.
- **"Yapılandırılan Gemini modeli bulunamadı"** hatası: Google AI Studio hesabınızda erişilebilir model adını kontrol edip `.env` içindeki `GEMINI_MODEL` değerini güncelleyin (ör. `gemini-3.8-flash` veya `gemini-3.5-flash-lite`).
- **Port 5000 zaten kullanımda**: `.env` dosyasında `FLASK_PORT=5050` gibi boş bir port tanımlayın.
- **Hız sınırı (429)**: Güvenlik için varsayılan olarak dakikada en fazla 10 yapay zekâ isteği kabul edilir; `.env` dosyasından `AI_RATE_LIMIT_PER_MINUTE` değerini düzenleyebilirsiniz.

---

## İnternete Yayınlama ve Google'da Görünür Yapma

Yerel bilgisayarda çalışan `http://127.0.0.1:5000` adresi internetten erişilemez ve Google aramalarında çıkmaz. Siteyi herkesin erişebileceği ve Google'da aratıldığında çıkacak hâle getirmek için:

1. **Canlı Yayın Hazırlıkları (projede hazır):**
   - `Procfile`, `render.yaml` ve `requirements.txt` (`gunicorn` Linux ortamında otomatik kurulur)
   - `/robots.txt` ve tüm sayfalar ile blog yazılarını içeren `/sitemap.xml`
   - `canonical`, `Open Graph`, `Twitter Card`, `favicon.svg` ve `GOOGLE_SITE_VERIFICATION` SEO meta etiketleri
   - Ters vekil (`TRUST_PROXY=true`) desteğiyle doğru IP bazlı hız sınırlama

2. **Ücretsiz Hosting Seçenekleri:**
   - **Render (GitHub ile önerilen):** `.env` dosyasını Git'e eklemeden projeyi özel veya açık bir GitHub reposuna yükleyin. [Render](https://render.com) üzerinde **New → Blueprint** ile `render.yaml` dosyasını seçin; panelde **yeni** bir `GEMINI_API_KEY` girin ve yayına alın (`https://skinai-xxxx.onrender.com`). Not: Ücretsiz planda disk kalıcı değildir; yeniden başlatmada başlangıç verileri otomatik oluşur, yalnızca sayaçlar sıfırlanır.
   - **PythonAnywhere (Git gerektirmeden):** [PythonAnywhere](https://www.pythonanywhere.com) üzerinde ücretsiz hesap açıp `SkinAI` dosyalarını yükleyin, **Web** sekmesinde Flask WSGI uygulamasını `app:app` olarak ayarlayın ve ortam değişkeni olarak `GEMINI_API_KEY` ekleyin.

3. **Google'da Aratıldığında Çıkması İçin (Google Search Console):**
   - Yayındaki HTTPS adresinizi (`SITE_URL`) [Google Search Console](https://search.google.com/search-console) paneline ekleyin.
   - Verilen HTML meta doğrulama kodunu hosting panelindeki `GOOGLE_SITE_VERIFICATION` ortam değişkenine girip doğrulayın.
   - **Site Haritaları (Sitemaps)** bölümünden `sitemap.xml` adresini (`https://alanadiniz.com/sitemap.xml`) gönderin. Google birkaç gün/hafta içinde sayfaları dizine ekleyecektir.
   - Kendi markalı adresinizi (ör. `skinai.com.tr`) kullanmak isterseniz alan adı satın alıp hosting DNS ayarlarına yönlendirebilirsiniz.

