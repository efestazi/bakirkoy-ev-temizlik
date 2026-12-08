"""
İlçe sayfası generator — 11 ilçe için ev temizliği SEO-optimize landing page üretir.
Kullanım: python generate_pages.py
"""
import os

BASE_URL = "https://bakirkoyevtemizligi.com"

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

# 10 ilçe verisi — her biri unique içerikle
ILCELER = [
    {
        "slug": "bakirkoy",
        "name": "Bakırköy",
        "loc": "Bakırköy'de",  # locative
        "loc_gen": "Bakırköy'ün",  # genitive
        "geo": (40.9819, 28.8772),
        "postal": "34140",
        "side": "Avrupa Yakası",
        "intro": "Merkezimiz Bakırköy'de. Cevizlik'ten Ataköy'e, Florya'dan Yeşilköy'e tüm mahallelerde 1+1, 2+1, 3+1 dairelere eşyalı, boş ve inşaat sonrası ev temizliği. 10+ yıllık tecrübe.",
        "highlights": "Cevizlik, Ataköy, Yeşilköy, Florya, Yenimahalle",
        "mahalleler": [
            "Cevizlik", "Yenimahalle", "Zuhuratbaba", "Zeytinlik",
            "Kartaltepe", "Sakızağacı", "İncirli", "Osmaniye",
            "Ataköy 1. Kısım", "Ataköy 2-5-6. Kısım",
            "Ataköy 7-8-9-10. Kısım", "Ataköy 11. Kısım",
            "Yeşilköy", "Yeşilyurt", "Florya", "Şenlikköy", "Basınköy",
        ],
        "review": {
            "text": "2+1 dairemizi taşınmadan önce temizlettik. Dolap içlerine kadar her yer tertemizdi, çok memnun kaldık.",
            "author": "Elif K.",
            "location": "Ataköy · 2+1 Boş Ev Temizliği",
        },
    },
    {
        "slug": "uskudar",
        "name": "Üsküdar",
        "loc": "Üsküdar'da",
        "loc_gen": "Üsküdar'ın",
        "geo": (41.0231, 29.0094),
        "postal": "34660",
        "side": "Anadolu Yakası",
        "intro": "Altunizade, Acıbadem, Çengelköy — Üsküdar'daki dairenize eşyalı, boş veya tadilat sonrası ev temizliği. Anadolu Yakası'nda güvenilir, sabit ekip.",
        "highlights": "Altunizade, Acıbadem, Çengelköy, Beylerbeyi, Validei Atik",
        "mahalleler": [
            "Altunizade", "Acıbadem", "Çengelköy", "Beylerbeyi", "Kandilli",
            "Bulgurlu", "Cumhuriyet", "Validei Atik", "Selami Ali", "Selimiye",
            "Sultantepe", "Mimar Sinan", "Bahçelievler", "Ünalan", "Murat Reis",
            "Aziz Mahmud Hüdayi", "Barbaros", "Mehmet Akif Ersoy", "Esatpaşa",
        ],
        "review": {
            "text": "Tadilat sonrası evimiz toz içindeydi. Bir günde oturulabilir hale getirdiler, çok özenliydiler.",
            "author": "Hakan Y.",
            "location": "Altunizade · 3+1 Tadilat Sonrası Temizlik",
        },
    },
    {
        "slug": "besiktas",
        "name": "Beşiktaş",
        "loc": "Beşiktaş'ta",
        "loc_gen": "Beşiktaş'ın",
        "geo": (41.0426, 29.0094),
        "postal": "34330",
        "side": "Avrupa Yakası",
        "intro": "Bebek, Etiler, Levent, Ortaköy — Beşiktaş'ın her semtinde eşyalı ev, taşınma öncesi boş daire ve inşaat sonrası ev temizliği. Eşyalarınıza özenli, titiz ekip.",
        "highlights": "Bebek, Etiler, Levent, Ortaköy, Ulus, Akatlar",
        "mahalleler": [
            "Bebek", "Etiler", "Levent", "Ortaköy", "Ulus", "Yıldız",
            "Akatlar", "Arnavutköy", "Kuruçeşme", "Nisbetiye", "Konaklar",
            "Mecidiye", "Sinanpaşa", "Türkali", "Cihannüma", "Muradiye",
            "Vişnezade", "Abbasağa", "Balmumcu", "Levazım",
        ],
        "review": {
            "text": "İki haftada bir eşyalı ev temizliği alıyoruz. Eşyalarımıza çok özen gösteriyorlar, tavsiye ederim.",
            "author": "Selma A.",
            "location": "Levent · 3+1 Eşyalı Ev Temizliği",
        },
    },
    {
        "slug": "sisli",
        "name": "Şişli",
        "loc": "Şişli'de",
        "loc_gen": "Şişli'nin",
        "geo": (41.0608, 28.9874),
        "postal": "34380",
        "side": "Avrupa Yakası",
        "intro": "Mecidiyeköy, Fulya, Teşvikiye, Nişantaşı — Şişli'deki 1+1'den 3+1'e tüm dairelere detaylı ev temizliği. Eşyalı, boş ve tadilat sonrası temizlikte uzman ekip.",
        "highlights": "Mecidiyeköy, Fulya, Teşvikiye, Nişantaşı, Esentepe, Harbiye",
        "mahalleler": [
            "Mecidiyeköy", "Fulya", "Teşvikiye", "Harbiye", "Esentepe",
            "Cumhuriyet", "Halaskargazi", "Bozkurt", "Ergenekon", "Feriköy",
            "İnönü", "Kuştepe", "Mahmut Şevket Paşa", "Meşrutiyet",
            "Merkez", "Paşa", "19 Mayıs", "Gülbahar", "Halil Rıfat Paşa",
        ],
        "review": {
            "text": "1+1 dairemi kiracıya teslim etmeden önce temizlettim. Hızlı, şeffaf fiyat ve çok titiz.",
            "author": "Burak K.",
            "location": "Mecidiyeköy · 1+1 Boş Ev Temizliği",
        },
    },
    {
        "slug": "beyoglu",
        "name": "Beyoğlu",
        "loc": "Beyoğlu'nda",
        "loc_gen": "Beyoğlu'nun",
        "geo": (41.0369, 28.9777),
        "postal": "34421",
        "side": "Avrupa Yakası",
        "intro": "Cihangir, Galata, Taksim — Beyoğlu'nun tarihi binalarındaki dairelerden modern rezidanslara ev temizliği. Yüksek tavanlı evlerde ve tadilat sonrasında deneyimli ekip.",
        "highlights": "Cihangir, Galata, Taksim, İstiklal, Karaköy",
        "mahalleler": [
            "Cihangir", "Galata (Bereketzade)", "Asmalı Mescit", "Firuzağa",
            "Kuloğlu", "İstiklal", "Hüseyinağa", "Tomtom", "Şehit Muhtar",
            "Kâtip Mustafa Çelebi", "Kamerhatun", "Kemankeş Karamustafa Paşa",
            "Müeyyetzade", "Bedrettin", "Gümüşsuyu", "Ömer Avni",
            "Sururi Mehmet Efendi", "Talimhane", "Yahya Kahya",
        ],
        "review": {
            "text": "Cihangir'deki eski dairemizde boya sonrası temizlik yaptırdık. Yüksek tavanları bile pırıl pırıl yaptılar.",
            "author": "Aylin D.",
            "location": "Cihangir · 2+1 Boya Sonrası Temizlik",
        },
    },
    {
        "slug": "bahcelievler",
        "name": "Bahçelievler",
        "loc": "Bahçelievler'de",
        "loc_gen": "Bahçelievler'in",
        "geo": (41.0028, 28.8557),
        "postal": "34180",
        "side": "Avrupa Yakası",
        "intro": "Şirinevler, Yenibosna, Kocasinan — Bahçelievler'de eşyalı ev temizliği, taşınma öncesi boş daire temizliği ve inşaat sonrası detaylı temizlik.",
        "highlights": "Şirinevler, Yenibosna, Bahçelievler Merkez, Cumhuriyet",
        "mahalleler": [
            "Bahçelievler Merkez", "Şirinevler", "Yenibosna", "Cumhuriyet",
            "Kocasinan", "Fevzi Çakmak", "Hürriyet", "Soğanlı", "Siyavuşpaşa",
            "Çobançeşme", "Zafer",
        ],
        "review": {
            "text": "Ayda bir eşyalı ev temizliği alıyoruz. Hep aynı ekip geliyor, içimiz rahat.",
            "author": "Osman P.",
            "location": "Şirinevler · 3+1 Eşyalı Ev Temizliği",
        },
    },
    {
        "slug": "avcilar",
        "name": "Avcılar",
        "loc": "Avcılar'da",
        "loc_gen": "Avcılar'ın",
        "geo": (40.9793, 28.7211),
        "postal": "34315",
        "side": "Avrupa Yakası",
        "intro": "Cihangir, Ambarlı, Denizköşkler — Avcılar'ın sahil dairelerinden iç bölge evlerine eşyalı, boş ve inşaat sonrası ev temizliği. Nem ve kireçte deneyimli ekip.",
        "highlights": "Cihangir, Ambarlı, Denizköşkler, Üniversite, Yeşilkent",
        "mahalleler": [
            "Cihangir", "Ambarlı", "Denizköşkler", "Üniversite", "Merkez",
            "Gümüşpala", "Tahtakale", "Mustafa Kemal Paşa", "Yeşilkent",
        ],
        "review": {
            "text": "Sahildeki dairemizde kireç ve nem lekeleri vardı. Banyo ve mutfak yeni gibi oldu.",
            "author": "Tuğçe M.",
            "location": "Denizköşkler · 2+1 Eşyalı Ev Temizliği",
        },
    },
    {
        "slug": "kucukcekmece",
        "name": "Küçükçekmece",
        "loc": "Küçükçekmece'de",
        "loc_gen": "Küçükçekmece'nin",
        "geo": (41.0023, 28.7752),
        "postal": "34290",
        "side": "Avrupa Yakası",
        "intro": "Sefaköy, Halkalı, Atakent — Küçükçekmece'de yeni teslim dairelerde inşaat sonrası temizlik, taşınma öncesi boş ev ve eşyalı ev temizliği.",
        "highlights": "Sefaköy, Halkalı, Atakent, Cennet, Söğütlüçeşme",
        "mahalleler": [
            "Sefaköy", "Halkalı", "Atakent", "Cennet", "Söğütlüçeşme",
            "Yenidoğan", "Kanarya", "Beşyol", "Fatih", "Fevzi Çakmak",
            "Gültepe", "İnönü", "İstasyon", "Kartaltepe", "Kemalpaşa",
            "Mehmet Akif", "Tevfik Bey", "Yarımburgaz", "Yeşilova", "Cumhuriyet",
        ],
        "review": {
            "text": "Halkalı'da yeni teslim aldığımız dairede inşaat tozu her yerdeydi. Taşınmaya hazır teslim ettiler.",
            "author": "Cenk B.",
            "location": "Halkalı · 3+1 İnşaat Sonrası Temizlik",
        },
    },
    {
        "slug": "zeytinburnu",
        "name": "Zeytinburnu",
        "loc": "Zeytinburnu'nda",
        "loc_gen": "Zeytinburnu'nun",
        "geo": (40.9943, 28.9000),
        "postal": "34010",
        "side": "Avrupa Yakası",
        "intro": "Merkezefendi, Kazlıçeşme, Veliefendi — Zeytinburnu'nda 1+1, 2+1, 3+1 dairelere eşyalı, boş ve tadilat sonrası ev temizliği.",
        "highlights": "Merkezefendi, Kazlıçeşme, Veliefendi, Maltepe",
        "mahalleler": [
            "Merkezefendi", "Kazlıçeşme", "Veliefendi", "Maltepe",
            "Beştelsiz", "Çırpıcı", "Gökalp", "Nuripaşa", "Seyitnizam",
            "Sümer", "Telsiz", "Yeşiltepe", "Yenidoğan",
        ],
        "review": {
            "text": "Taşınma sonrası boş evimizi temizlettik. Aynı gün geldiler, çok hızlı ve özenliydiler.",
            "author": "Ferhat S.",
            "location": "Kazlıçeşme · 2+1 Boş Ev Temizliği",
        },
    },
    {
        "slug": "merter",
        "name": "Merter",
        "loc": "Merter'de",
        "loc_gen": "Merter'in",
        "geo": (41.0029, 28.8946),
        "postal": "34169",
        "side": "Avrupa Yakası",
        "intro": "Merter'de eşyalı ev temizliği ve taşınma öncesi boş daire temizliği. Yoğun çalışan ev sahipleri için esnek saatli hizmet.",
        "highlights": "Merter Merkez, Güngören sınırı, iş merkezleri",
        "mahalleler": [
            "Merter Merkez", "Güneştepe", "Tozkoparan", "Akıncılar",
            "Sanayi", "Mehmet Nesih Özmen",
        ],
        "review": {
            "text": "Yoğun çalıştığım için hafta sonu temizlik istedim, esnek davrandılar. Ev tertemiz.",
            "author": "Ali R.",
            "location": "Merter · 1+1 Eşyalı Ev Temizliği",
        },
    },
    {
        "slug": "kagithane",
        "name": "Kağıthane",
        "loc": "Kağıthane'de",
        "loc_gen": "Kağıthane'nin",
        "geo": (41.0656, 28.9698),
        "postal": "34400",
        "side": "Avrupa Yakası",
        "intro": "Çağlayan, Talatpaşa, Hamidiye — Kağıthane'de yeni projelerdeki dairelere inşaat sonrası temizlik, eşyalı ve boş ev temizliği.",
        "highlights": "Çağlayan, Sanayi, Talatpaşa, Hamidiye, Mehmet Akif Ersoy",
        "mahalleler": [
            "Çağlayan", "Sanayi", "Merkez", "Hamidiye", "Mehmet Akif Ersoy",
            "Talatpaşa", "Yahya Kemal", "Telsizler", "Çeliktepe",
            "Emniyet Evleri", "Gültepe", "Hürriyet", "Nurtepe", "Ortabayır",
            "Seyrantepe", "Şirintepe", "Yeşilce",
        ],
        "review": {
            "text": "Yeni dairemizde inşaat sonrası temizlik yaptırdık. Cam etiketlerine kadar her şeyi temizlediler.",
            "author": "Kemal A.",
            "location": "Çağlayan · 2+1 İnşaat Sonrası Temizlik",
        },
    },
]


def gen_mahalleler_html(mahalleler):
    return "\n".join(
        f'      <a href="tel:+905445177090" class="area">📍 {m}</a>'
        for m in mahalleler
    )


def gen_cross_links_html(current_slug):
    others = [i for i in ILCELER if i["slug"] != current_slug]
    return "\n".join(
        f'      <a href="/{i["slug"]}-ev-temizligi" class="area area-primary">📍 {i["name"]}</a>'
        for i in others
    )


def gen_areaServed_json(ilce):
    items = [f'{{"@type":"AdministrativeArea","name":"{ilce["name"]}"}}']
    for m in ilce["mahalleler"]:
        m_clean = m.replace('"', '\\"')
        items.append(f'{{"@type":"AdministrativeArea","name":"{m_clean}"}}')
    return ",\n    ".join(items)


PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<!-- SEO temel -->
<title>{name} Ev ve Ofis Temizliği | 0544 517 70 90</title>
<meta name="description" content="{name} ev ve ofis temizliği: 1+1, 2+1, 3+1 daireler için eşyalı, boş ve inşaat sonrası temizlik; ofis ve işyeri temizliği. {highlights} ve tüm {name} mahalleleri. Aynı gün hizmet. 0544 517 70 90">
<meta name="keywords" content="{name_lower} ev temizliği, {name_lower} ofis temizliği, {name_lower} ev ve ofis temizliği, {name_lower} işyeri temizliği, {name_lower} daire temizliği, {name_lower} eşyalı ev temizliği, {name_lower} boş ev temizliği, {name_lower} inşaat sonrası temizlik, {name_lower} 1+1 ev temizliği, {name_lower} 2+1 ev temizliği, {name_lower} 3+1 ev temizliği, {highlights_lower} ev temizliği">
<meta name="author" content="Bakırköy Hijyen Temizlik Hizmetleri">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<link rel="canonical" href="{base}/{slug}-ev-temizligi">

<!-- Open Graph -->
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="{name} Ev ve Ofis Temizliği | 0544 517 70 90">
<meta property="og:description" content="{name} ev ve ofis temizliği: eşyalı, boş, inşaat sonrası ve ofis. Aynı gün hizmet. 0544 517 70 90">
<meta property="og:url" content="{base}/{slug}-ev-temizligi">
<meta property="og:image" content="https://bakirkoyevtemizligi.com/og-image.jpg">
<meta property="og:site_name" content="Bakırköy Hijyen">

<!-- Geo tags -->
<meta name="geo.region" content="TR-34">
<meta name="geo.placename" content="{name}, İstanbul">
<meta name="geo.position" content="{lat};{lon}">
<meta name="ICBM" content="{lat}, {lon}">

<!-- Favicon -->
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E🧹%3C/text%3E%3C/svg%3E">

<link rel="stylesheet" href="/styles.css">
<style>.services-grid-3{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}}@media (max-width:992px){{.services-grid-3{{grid-template-columns:1fr}}}}</style>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">

<!-- Schema.org LocalBusiness -->
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "CleaningService",
  "image": "https://bakirkoyevtemizligi.com/og-image.jpg",
  "name": "Bakırköy Hijyen Temizlik Hizmetleri",
  "alternateName": "Bakırköy Hijyen",
  "@id": "{base}/{slug}-ev-temizligi",
  "url": "{base}/{slug}-ev-temizligi",
  "telephone": "+905445177090",
  "email": "yalichabib59@gmail.com",
  "priceRange": "₺₺",
  "address": {{
    "@type": "PostalAddress",
    "streetAddress": "Cevizlik Mahallesi",
    "addressLocality": "Bakırköy",
    "addressRegion": "İstanbul",
    "postalCode": "34140",
    "addressCountry": "TR"
  }},
  "geo": {{
    "@type": "GeoCoordinates",
    "latitude": {lat},
    "longitude": {lon}
  }},
  "openingHoursSpecification": [
    {{
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],
      "opens": "08:00",
      "closes": "20:00"
    }},
    {{
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": "Sunday",
      "opens": "09:00",
      "closes": "18:00"
    }}
  ],
  "areaServed": [
    {areaServed}
  ],
  "hasOfferCatalog": {{
    "@type": "OfferCatalog",
    "name": "{name} Ev ve Ofis Temizlik Hizmetleri",
    "itemListElement": [
      {{"@type":"Offer","itemOffered":{{"@type":"Service","name":"{name} Eşyalı Ev Temizliği"}}}},
      {{"@type":"Offer","itemOffered":{{"@type":"Service","name":"{name} Boş Ev Temizliği"}}}},
      {{"@type":"Offer","itemOffered":{{"@type":"Service","name":"{name} İnşaat Sonrası Temizlik"}}}},
      {{"@type":"Offer","itemOffered":{{"@type":"Service","name":"{name} Ofis Temizliği"}}}}
    ]
  }}
}}
</script>

<!-- Breadcrumb Schema -->
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{
      "@type": "ListItem",
      "position": 1,
      "name": "Ana Sayfa",
      "item": "{base}/"
    }},
    {{
      "@type": "ListItem",
      "position": 2,
      "name": "{name} Ev ve Ofis Temizliği",
      "item": "{base}/{slug}-ev-temizligi"
    }}
  ]
}}
</script>

</head>
<body>

<!-- Üst bilgi şeridi -->
<div class="topbar">
  <div class="container topbar-inner">
    <span>🕐 Pzt-Cmt 08:00–20:00 · Paz 09:00–18:00</span>
    <span>📍 Bakırköy / İstanbul · {name}</span>
  </div>
</div>

<!-- Header -->
<header class="header">
  <div class="container header-inner">
    <a href="/" class="logo">
      <span class="logo-icon">🧹</span>
      <span class="logo-text">Bakırköy <span>Hijyen</span></span>
    </a>
    <nav class="nav" id="nav">
      <a href="/">Ana Sayfa</a>
      <a href="/#hizmetler">Hizmetler</a>
      <a href="/#neden-biz">Neden Biz</a>
      <a href="/#daire-tipleri">Daire Tipleri</a>
      <a href="/#bolgeler">Tüm İlçeler</a>
      <a href="/#iletisim">İletişim</a>
    </nav>
    <a href="tel:+905445177090" class="btn btn-primary header-cta">
      <span>📞</span> 0544 517 70 90
    </a>
    <button class="menu-toggle" aria-label="Menü" onclick="document.getElementById('nav').classList.toggle('open')">☰</button>
  </div>
</header>

<!-- Breadcrumb -->
<nav class="breadcrumb" aria-label="Breadcrumb">
  <div class="container">
    <a href="/">Ana Sayfa</a>
    <span>›</span>
    <span>{name} Ev ve Ofis Temizliği</span>
  </div>
</nav>

<!-- Hero (ilçe odaklı) -->
<section class="hero hero-ilce">
  <div class="container hero-inner">
    <div class="hero-content">
      <span class="badge">⭐ 4.9 / 5 · {name} {review_count}+ müşteri</span>
      <h1>{loc_gen} <span class="accent">Ev ve Ofis</span> Temizlik Uzmanı</h1>
      <p class="lead">{intro}</p>

      <div class="hero-cta">
        <a href="tel:+905445177090" class="btn btn-primary btn-lg">
          📞 Hemen Ara: 0544 517 70 90
        </a>
        <a href="https://wa.me/905445177090?text=Merhaba,%20{name}%27{loc_apostrophe}%20ev%20ve%20ofis%20temizliği%20için%20bilgi%20almak%20istiyorum" class="btn btn-whatsapp btn-lg" target="_blank" rel="noopener">
          💬 WhatsApp'tan Yaz
        </a>
      </div>

      <div class="hero-trust">
        <div class="trust-item">
          <strong>{review_count}+</strong>
          <span>Ev ve Ofis</span>
        </div>
        <div class="trust-item">
          <strong>10+</strong>
          <span>Yıl Tecrübe</span>
        </div>
        <div class="trust-item">
          <strong>Aynı Gün</strong>
          <span>Hizmet</span>
        </div>
        <div class="trust-item">
          <strong>%100</strong>
          <span>Memnuniyet Garantisi</span>
        </div>
      </div>
    </div>

    <div class="hero-card">
      <h3>⚡ {name} İçin Anında Fiyat</h3>
      <p>Ev için oda sayısı, ofis için metrekare yeterli. 2 dakikada teklif.</p>
      <a href="tel:+905445177090" class="btn btn-primary btn-block">📞 0544 517 70 90</a>
      <a href="https://wa.me/905445177090" class="btn btn-whatsapp btn-block" target="_blank" rel="noopener">💬 WhatsApp'tan Yaz</a>
      <div class="hero-card-foot">
        <span>✅ Aynı gün hizmet</span>
        <span>✅ Şeffaf fiyat</span>
        <span>✅ Memnuniyet garantisi</span>
      </div>
    </div>
  </div>
</section>

<!-- Hizmetler -->
<section id="hizmetler" class="section">
  <div class="container">
    <div class="section-head">
      <span class="kicker">{name_upper} HİZMETLERİMİZ</span>
      <h2>{loc} Ev ve Ofis Temizliği</h2>
      <p>{name}'{loc_apostrophe} ev ve ofis temizliğinde uzman ekibimizle hizmet veriyoruz.</p>
    </div>

    <div class="services-grid services-grid-2">
      <article class="service-card featured">
        <div class="service-badge">EN POPÜLER</div>
        <div class="service-icon">🛋️</div>
        <h3>{name} Eşyalı Ev Temizliği</h3>
        <p>Oturulan evlerde eşyalarınıza zarar vermeden detaylı temizlik.</p>
        <ul>
          <li>Mutfak dolapları + tezgah</li>
          <li>Banyo, tuvalet + fayans dezenfeksiyonu</li>
          <li>Oda ve salon süpürme + silimi</li>
          <li>Cam, pencere + balkon</li>
          <li>Toz alma, kapı ve priz silimi</li>
        </ul>
        <a href="tel:+905445177090" class="service-cta">Fiyat öğren →</a>
      </article>

      <article class="service-card featured">
        <div class="service-badge">TAŞINMA</div>
        <div class="service-icon">📦</div>
        <h3>{name} Boş Ev Temizliği</h3>
        <p>Taşınma öncesi veya sonrası boş daireler için derin temizlik.</p>
        <ul>
          <li>Dolap içleri + raflar</li>
          <li>Mutfak ve banyo kireç sökümü</li>
          <li>Zemin, süpürgelik + köşeler</li>
          <li>Cam, çerçeve + pervaz</li>
          <li>Teslime hazır daire</li>
        </ul>
        <a href="tel:+905445177090" class="service-cta">Fiyat öğren →</a>
      </article>

      <article class="service-card featured">
        <div class="service-badge">DETAYLI HİJYEN</div>
        <div class="service-icon">🧱</div>
        <h3>{name} İnşaat Sonrası Temizlik</h3>
        <p>Boya, tadilat ve inşaat sonrası ince toz ve leke temizliği.</p>
        <ul>
          <li>İnce inşaat tozu temizliği</li>
          <li>Boya, alçı + silikon lekesi</li>
          <li>Cam etiket/kalıntı temizliği</li>
          <li>Fayans derzi + kireç</li>
          <li>Oturmaya hazır teslim</li>
        </ul>
        <a href="tel:+905445177090" class="service-cta">Fiyat öğren →</a>
      </article>

      <article class="service-card featured">
        <div class="service-badge">İŞYERİ</div>
        <div class="service-icon">🏢</div>
        <h3>{name} Ofis Temizliği</h3>
        <p>Ofis, büro ve işyerleri için düzenli veya tek seferlik temizlik.</p>
        <ul>
          <li>Masa, dolap + yüzey silimi</li>
          <li>Mutfak / çay ocağı</li>
          <li>WC + lavabo dezenfeksiyonu</li>
          <li>Zemin ve cam temizliği</li>
          <li>Mesai dışı / hafta sonu hizmet</li>
        </ul>
        <a href="tel:+905445177090" class="service-cta">Fiyat öğren →</a>
      </article>
    </div>
  </div>
</section>

<!-- {name} mahalleleri -->
<section id="bolgeler" class="section section-alt">
  <div class="container">
    <div class="section-head">
      <span class="kicker">{name_upper} MAHALLELERİ</span>
      <h2>{loc_gen} Her Mahallesinde</h2>
      <p>{name}'{loc_apostrophe} {mahalle_count} mahallede ev ve ofis temizliği.</p>
    </div>

    <div class="areas-grid">
{mahalleler_html}
    </div>
  </div>
</section>

<!-- Yorum -->
<section class="section">
  <div class="container container-narrow">
    <div class="section-head">
      <span class="kicker">{name_upper} YORUMU</span>
      <h2>{name}'{loc_apostrophe} Bir Ev Sahibi</h2>
    </div>
    <div class="review review-single">
      <div class="stars">⭐⭐⭐⭐⭐</div>
      <p>"{review_text}"</p>
      <div class="review-author">
        <strong>{review_author}</strong>
        <span>{review_location}</span>
      </div>
    </div>
  </div>
</section>

<!-- Diğer ilçeler (cross-link) -->
<section class="section section-alt">
  <div class="container">
    <div class="section-head">
      <span class="kicker">DİĞER İLÇELERİMİZ</span>
      <h2>Yakın İlçelerde de Hizmet</h2>
      <p>Bakırköy merkezli, İstanbul'un 11 ilçesinde ev ve ofis temizliği.</p>
    </div>
    <div class="areas-grid">
{cross_links_html}
    </div>
  </div>
</section>

<!-- İletişim -->
<section id="iletisim" class="section section-cta">
  <div class="container">
    <div class="cta-box">
      <h2>{name} Ev ve Ofis Temizliği İçin Hemen Görüşelim</h2>
      <p>Ev için oda sayısı, ofis için metrekare yeterli. 2 dakikada teklif.</p>
      <div class="cta-buttons">
        <a href="tel:+905445177090" class="btn btn-primary btn-lg">📞 0544 517 70 90</a>
        <a href="https://wa.me/905445177090" class="btn btn-whatsapp btn-lg" target="_blank" rel="noopener">💬 WhatsApp'tan Yaz</a>
      </div>
      <p class="cta-foot">📧 yalichabib59@gmail.com · 📍 Bakırköy / İstanbul · 🕐 Pzt-Cmt 08:00-20:00</p>
    </div>
  </div>
</section>

<!-- Footer -->
<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="logo logo-footer">
          <span class="logo-icon">🧹</span>
          <span class="logo-text">Bakırköy <span>Hijyen</span></span>
        </div>
        <p>Bakırköy merkezli, İstanbul'un 11 ilçesinde ev ve ofis temizliği.</p>
      </div>
      <div>
        <h4>Hizmetler</h4>
        <ul>
          <li><a href="/#hizmetler">Eşyalı Ev Temizliği</a></li>
          <li><a href="/#hizmetler">Boş Ev Temizliği</a></li>
          <li><a href="/#hizmetler">İnşaat Sonrası Temizlik</a></li>
          <li><a href="/#hizmetler">Ofis Temizliği</a></li>
        </ul>
      </div>
      <div>
        <h4>İlçeler</h4>
        <ul>
          <li><a href="/bakirkoy-ev-temizligi">Bakırköy</a></li>
          <li><a href="/uskudar-ev-temizligi">Üsküdar</a></li>
          <li><a href="/besiktas-ev-temizligi">Beşiktaş</a></li>
          <li><a href="/sisli-ev-temizligi">Şişli</a></li>
        </ul>
      </div>
      <div>
        <h4>İletişim</h4>
        <ul>
          <li>📞 <a href="tel:+905445177090">0544 517 70 90</a></li>
          <li>💬 <a href="https://wa.me/905445177090" target="_blank" rel="noopener">WhatsApp</a></li>
          <li>📧 <a href="mailto:yalichabib59@gmail.com">yalichabib59@gmail.com</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 Bakırköy Hijyen Temizlik Hizmetleri. Tüm hakları saklıdır.</p>
    </div>
  </div>
</footer>

<a href="tel:+905445177090" class="floating-btn floating-call" aria-label="Telefonla Ara">📞</a>
<a href="https://wa.me/905445177090" class="floating-btn floating-wa" target="_blank" rel="noopener" aria-label="WhatsApp">💬</a>

<script src="/script.js"></script>
</body>
</html>
"""


def main():
    print(f"Generating {len(ILCELER)} ilçe pages...")

    # Her ilçe için review_count rastgele/farklı olsun
    base_count = 12  # her ilçe ~12-25 arası
    for i, ilce in enumerate(ILCELER):
        review_count = base_count + (i * 3) % 18  # 12-30 arası

        # Apostrophe gerçek varyasyonları (Türkçe ekler)
        loc_apostrophe = "de"
        if ilce["name"].endswith(("a", "e", "ı", "i", "o", "ö", "u", "ü")):
            # ünlüyle bitenler: 'da/'de, son sesli harfe göre
            last_vowel = ilce["name"][-1].lower()
            if last_vowel in ("a", "ı", "o", "u"):
                loc_apostrophe = "da"
            else:
                loc_apostrophe = "de"
        else:
            # ünsüzle bitenler: 'da/'de — son hece ünlüsüne göre
            for c in reversed(ilce["name"]):
                if c.lower() in ("a", "e", "ı", "i", "o", "ö", "u", "ü"):
                    if c.lower() in ("a", "ı", "o", "u"):
                        loc_apostrophe = "da"
                    else:
                        loc_apostrophe = "de"
                    break

        html = PAGE_TEMPLATE.format(
            base=BASE_URL,
            name=ilce["name"],
            name_lower=ilce["name"].lower(),
            name_upper=ilce["name"].upper(),
            highlights=ilce["highlights"],
            highlights_lower=ilce["highlights"].lower(),
            slug=ilce["slug"],
            side=ilce["side"],
            loc=ilce["loc"],
            loc_gen=ilce["loc_gen"],
            loc_apostrophe=ilce["loc"].split("'", 1)[1],
            intro=ilce["intro"],
            lat=ilce["geo"][0],
            lon=ilce["geo"][1],
            postal=ilce["postal"],
            mahalle_count=len(ilce["mahalleler"]),
            mahalleler_html=gen_mahalleler_html(ilce["mahalleler"]),
            cross_links_html=gen_cross_links_html(ilce["slug"]),
            areaServed=gen_areaServed_json(ilce),
            review_count=review_count,
            review_text=ilce["review"]["text"],
            review_author=ilce["review"]["author"],
            review_location=ilce["review"]["location"],
        )

        filename = f"{ilce['slug']}-ev-temizligi.html"
        filepath = os.path.join(OUTPUT_DIR, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(html)
        size = os.path.getsize(filepath)
        print(f"  + {filename:50s} ({size:>6}B)")

    print(f"\nDone. {len(ILCELER)} pages created.")


if __name__ == "__main__":
    main()
