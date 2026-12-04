<div align="center">

<h1>Müşteri360</h1>

<p><strong>Müşteri ilişkileri ve sipariş takibi, tek bir çalışma alanında.</strong></p>

<p>Müşteri kayıtlarından teslimat takibine kadar günlük CRM işlerinizi tek bir yerde yönetin.<br>
Türkçe arayüz · FastAPI · PostgreSQL</p>

<p>
  <a href="https://musteri-takip-sistemi-kurulumu.vercel.app/"><img alt="Canlı uygulama" src="https://img.shields.io/badge/Canl%C4%B1%20uygulama-A%C3%A7-3569e8?style=flat-square"></a>
  <img alt="Vercel" src="https://img.shields.io/badge/Bar%C4%B1nd%C4%B1rma-Vercel-111827?style=flat-square&logo=vercel&logoColor=white">
  <img alt="Python ve FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/Veritaban%C4%B1-Neon%20PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white">
</p>

<p><a href="#features">Özellikler</a> · <a href="#architecture">Mimari</a> · <a href="#local-development">Yerel geliştirme</a> · <a href="#deployment">Dağıtım</a> · <a href="#testing">Testler</a> · <a href="#security">Güvenlik</a></p>

</div>

---

<a id="overview"></a>
## Genel bakış

Müşteri360; müşteri kayıtlarını, satın alma geçmişini, siparişleri ve teslimat durumlarını tek yerde takip etmek için geliştirilmiş Türkçe bir CRM uygulamasıdır. Uygulama, mevcut PostgreSQL veritabanını kullanır ve müşteri verilerini oturum açmış kullanıcıya göre sınırlar.

> **Mesajlaşma hakkında:** SMS ve WhatsApp bağlantıları kullanıcının kendi mesaj uygulamasını açar. Sipariş durumu değişiklikleri ve gecikme uyarıları demo amaçlı uygulama kayıtlarıdır; gerçek SMS veya WhatsApp gönderimi yapılmaz.

<a id="features"></a>
## Özellikler

| Alan | Özellikler |
| --- | --- |
| **Müşteri yönetimi** | Müşteri ekleme, düzenleme, arama, filtreleme, sıralama, sayfa başına 50 kayıt ve onaylı silme |
| **Müşteri geçmişi** | Satın alma, iade ve değişim kayıtlarını görüntüleme ve yönetme |
| **CSV aktarımı** | Dosya başına 500 kayda kadar müşteri verisini içe aktarma |
| **Sipariş ve teslimat** | Sipariş oluşturma, durum güncelleme ve 0–365 gün arası isteğe bağlı tahmini teslim süresi belirleme |
| **Raporlama** | Aylık sipariş hacmi, sipariş durumları, müşteri segmentleri ve öne çıkan müşteriler |
| **Hesap güvenliği** | E-posta/parola ile giriş, parola sıfırlama, CSRF ve oturum koruması |

<a id="architecture"></a>
## Mimari

```mermaid
flowchart LR
    Browser["Kullanıcı tarayıcısı"]
    App["Vercel<br/>FastAPI · arayüz, oturum ve iş mantığı"]
    DB[("Neon PostgreSQL<br/>Hesap ve CRM verileri")]
    Cron["Vercel Cron<br/>Her gün 05:00 UTC"]

    Browser -->|"HTTPS"| App
    App -->|"Kullanıcı kapsamlı sorgular"| DB
    Cron -->|"/api/cron/delivery-check"| App
```

Uygulama, Vercel'de tek bir FastAPI Python fonksiyonu olarak çalışır. Ayrı bir uygulama sunucusu veya Next.js yönlendirme katmanı gerekmez. Neon PostgreSQL hesap ve CRM verileri için kalıcı veri kaynağıdır; havuzlu (`-pooler`) bağlantı adresi önerilir.

### Kod yapısı

| Yol | Sorumluluk |
| --- | --- |
| `index.py` | Vercel giriş noktası; FastAPI uygulamasını dışa aktarır |
| `requirements.txt` | Python bağımlılıkları |
| `python_service/main.py` | FastAPI uygulaması ve router kayıtları |
| `python_service/routers/` | HTML sayfaları, form işlemleri ve JSON API uçları |
| `python_service/services/` | Müşteri, sipariş, rapor ve bildirim iş mantığı |
| `python_service/config.py`, `db.py`, `security.py` | Yapılandırma, PostgreSQL, oturum, CSRF ve parola işlemleri |
| `python_service/migrate.py`, `migrations/` | Şema güncelleme komutu ve sıralı SQL migration'ları |

Better Auth döneminden kalan hesaplar ve CRM verileri aynı veritabanında korunur. Python uygulaması mevcut parola karmalarıyla uyumlu kimlik bilgilerini doğrular. Eski oturumlar taşınmadığından geçişten sonra yeniden giriş gerekir.

<a id="technology"></a>
## Teknoloji yığını

| Katman | Teknoloji |
| --- | --- |
| Barındırma ve zamanlanmış görev | Vercel, Vercel Cron |
| Uygulama ve API | Python 3.12+, FastAPI, Jinja2 |
| Veritabanı | PostgreSQL (Neon), Psycopg 3 |
| Oturum ve parola | PostgreSQL oturumları, Better Auth uyumlu scrypt |

<a id="local-development"></a>
## Yerel geliştirme

### Gereksinimler

- Python 3.12 veya üzeri
- Uygulamaya erişebilen bir PostgreSQL veritabanı
- İsteğe bağlı: yerel PostgreSQL'i Docker ile çalıştırmak için Docker

Depoyu klonlayıp sanal ortamı hazırlayın. Yerel PostgreSQL'iniz yoksa aşağıdaki isteğe bağlı Docker komutuyla bir geliştirme veritabanı başlatabilirsiniz:

```powershell
git clone https://github.com/ndonmez0922-gif/musteri-takip-sistemi-kurulumu.git
cd musteri-takip-sistemi-kurulumu
docker run --name musteri360-db -e POSTGRES_PASSWORD=dev-password -e POSTGRES_DB=musteri360 -p 5432:5432 -d postgres:17
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Yerel veritabanı bağlantısını ve uygulama origin'ini ayarlayıp şemayı uygulayın:

```powershell
$env:DATABASE_URL = "postgresql://postgres:dev-password@127.0.0.1:5432/musteri360"
$env:APP_BASE_URL = "http://127.0.0.1:8000"
$env:COOKIE_SECURE = "false"
python python_service/migrate.py
uvicorn index:app --host 127.0.0.1 --port 8000
```

macOS/Linux'ta `source .venv/bin/activate` ile sanal ortamı etkinleştirin. Shell'inizde bu geliştirme veritabanı için `DATABASE_URL`, `APP_BASE_URL` ve `COOKIE_SECURE` değişkenlerini tanımlayıp migration ve sunucu komutlarını çalıştırın:

```bash
export DATABASE_URL="postgresql://postgres:dev-password@127.0.0.1:5432/musteri360"
export APP_BASE_URL="http://127.0.0.1:8000"
export COOKIE_SECURE="false"
python python_service/migrate.py
uvicorn index:app --host 127.0.0.1 --port 8000
```

Uygulamayı [`http://127.0.0.1:8000`](http://127.0.0.1:8000) adresinde açın; adres `APP_BASE_URL` ile aynı origin olmalıdır. `/health` endpoint'i `{"ok":true}` yanıtı verir.

> Docker komutundaki parola yalnızca yerel geliştirme içindir. Üretimde güçlü kimlik bilgileri kullanın; gerçek erişim bilgilerini kaynak koduna veya Git'e eklemeyin.

<a id="deployment"></a>
## Dağıtım · Vercel

1. Üretim PostgreSQL veritabanının yedeğini alın ve Vercel'in gerekli ortam değişkenlerine erişebildiğini doğrulayın.
2. Depoyu Vercel'e aktarın. Framework preset olarak **Other** seçilebilir; Vercel kökteki `index.py` giriş noktasını ve `requirements.txt` bağımlılıklarını kullanır.
3. Neon veritabanını Vercel projesine bağlayın veya `DATABASE_URL` değerini elle tanımlayın. Neon'un havuzlu bağlantı adresi önerilir.
4. Üretim ortamı (ve kullanılıyorsa Preview) için aşağıdaki değişkenleri yapılandırın:

| Değişken | Gereklilik | Açıklama |
| --- | --- | --- |
| `DATABASE_URL` | Gerekli | PostgreSQL bağlantı adresi; Neon bağlantısı projeye otomatik ekleyebilir |
| `APP_BASE_URL` | Gerekli | Uygulamanın herkese açık origin'i; birden fazla origin virgülle ayrılabilir |
| `COOKIE_SECURE` | Üretimde gerekli | HTTPS çerezleri ve HSTS için `true` |
| `CRON_SECRET` | Günlük görev için gerekli | Vercel Cron'un `Authorization` başlığında gönderdiği güçlü rastgele değer |
| `GMAIL_USER`, `GMAIL_APP_PASSWORD` | Parola sıfırlama için | Gmail gönderen adresi ve boşluksuz App Password |
| `SMTP_HOST`, `SMTP_PORT` | İsteğe bağlı | SMTP sunucusu; varsayılan `smtp.gmail.com:465` |
| `PYTHON_API_SECRET` | Eski API için | Eski dahili `/api/v1` uçlarındaki `X-Internal-Token` ortak sırrı; UI veya Cron için gerekmez |

Parola sıfırlama e-postalarını kullanacaksanız Gmail App Password veya SMTP bilgilerini ekleyin. Güçlü bir `CRON_SECRET` üretmek için:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Vercel build'i `vercel.json` içindeki komutla veritabanı migration'larını uygular. Migration başarısız olursa build de başarısız olur; migration'lar yinelenebilir ve mevcut hesapları/verileri silmez. Günlük Cron, Hobby planında 05:00–05:59 UTC aralığında bir kez çalışır ve yalnızca production dağıtımında etkindir. Dağıtım sonrası `/health` endpoint'ini kontrol edin.

Daha ayrıntılı ortam değişkenleri, migration ve hesap uyumluluğu bilgileri için [Python servis kılavuzuna](docs/python-backend.md) bakın.

<a id="testing"></a>
## Testler

Python servis testlerini depo kökünden çalıştırın:

```powershell
pip install -r requirements.txt
python -m unittest discover -s python_service -p "test*.py" -v
```

macOS/Linux'ta aynı Python komutu kullanılabilir. Testler veritabanı bağlantısı gerektirmez.

<a id="security"></a>
## Güvenlik ve veri

- Parolalar düz metin olarak saklanmaz; session token'ları veritabanında hash'li tutulur.
- Oturum çerezleri `HttpOnly` ve `SameSite=Lax` olarak ayarlanır; yazma istekleri CSRF ve origin kontrolleriyle korunur.
- Müşteri, işlem, sipariş ve rapor sorguları oturum açmış kullanıcının kimliğiyle sınırlandırılır.
- Veritabanı ve e-posta sırlarını yalnızca sunucu ortam değişkenlerinde tutun; Git'e veya `NEXT_PUBLIC_` değişkenlerine eklemeyin.
- SMS ve WhatsApp entegrasyonları gerçek mesaj göndermez; demo bildirimleri yalnızca uygulama içinde kaydedilir.
