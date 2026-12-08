# Bakırköy Hijyen — Ev Temizliği Sitesi

Bakırköy / İstanbul odaklı **ev ve daire temizliği** sitesi (1+1, 2+1, 3+1 · eşyalı · boş · inşaat sonrası).

- **Marka:** Bakırköy Hijyen
- **Telefon / WhatsApp:** 0544 517 70 90
- **Hizmet bölgesi:** Bakırköy / İstanbul

## Yapı

```
index.html                  # Ana sayfa
*-ev-temizligi.html         # 11 ilçe landing page (generate_pages.py üretir)
styles.css · script.js      # Stil + smooth scroll
vercel.json                 # Vercel config (cleanUrls + güvenlik başlıkları)
robots.txt · sitemap.xml    # SEO
generate_pages.py           # İlçe sayfası üretici
deploy.py                   # Vercel API deploy (VERCEL_TOKEN ortam değişkeni gerekir)
```

## İlçe sayfalarını yeniden üret

```bash
python generate_pages.py
```

## Deploy

GitHub `main` dalına push → Vercel otomatik deploy eder.

## Arama motoru bildirimi (IndexNow)

Bing / Yandex için IndexNow anahtar dosyası: `da2f22e0cd34aa44645f3abadf2bcfef.txt` (silmeyin). Büyük bir içerik değişikliğinden sonra
yayın bittikten sonra şu adrese site haritasındaki URL'ler gönderilebilir: `https://api.indexnow.org/indexnow`
(gövde: `{"host":"bakirkoyevtemizligi.com","key":"da2f22e0cd34aa44645f3abadf2bcfef","keyLocation":"https://bakirkoyevtemizligi.com/da2f22e0cd34aa44645f3abadf2bcfef.txt","urlList":[...]}`).
Google için Search Console + `sitemap.xml` kullanılır. Sayfalarda puan/yorum şeması (AggregateRating) kullanılmaz —
gerçek Google yorumları gelmeden eklenmemeli.
