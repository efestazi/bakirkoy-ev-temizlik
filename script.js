// Smooth scroll için header offset düzeltmesi
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener('click', function(e) {
    const target = document.querySelector(this.getAttribute('href'));
    if (target) {
      e.preventDefault();
      const headerH = document.querySelector('.header').offsetHeight;
      window.scrollTo({
        top: target.offsetTop - headerH - 20,
        behavior: 'smooth'
      });
      // Mobil menüyü kapat
      document.getElementById('nav')?.classList.remove('open');
    }
  });
});

// Sayfa scroll edilince floating butonları göster (mobilde)
let lastScroll = 0;
window.addEventListener('scroll', () => {
  const currentScroll = window.pageYOffset;
  const floats = document.querySelectorAll('.floating-btn');
  if (currentScroll > 200) {
    floats.forEach(f => f.style.opacity = '1');
  } else {
    floats.forEach(f => f.style.opacity = '0.85');
  }
  lastScroll = currentScroll;
});

// Telefon tıklama eventi (analytics için hazır - sonra Google Analytics eklenir)
document.querySelectorAll('a[href^="tel:"]').forEach(link => {
  link.addEventListener('click', () => {
    // gtag('event', 'phone_call', { 'event_category': 'engagement' });
    console.log('Phone CTA clicked');
  });
});

// WhatsApp tıklama eventi
document.querySelectorAll('a[href*="wa.me"]').forEach(link => {
  link.addEventListener('click', () => {
    // gtag('event', 'whatsapp_click', { 'event_category': 'engagement' });
    console.log('WhatsApp CTA clicked');
  });
});
