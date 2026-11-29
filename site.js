const form = document.querySelector('#is-talebi');
const service = document.querySelector('#hizmet');
const whatsappLink = document.querySelector('.contact-actions [data-contact="whatsapp"]');
const submit = form.querySelector('button[type="submit"]');

const requestedService = new URLSearchParams(window.location.search).get('hizmet');
if (requestedService && Array.from(service.options).some((option) => option.value === requestedService)) {
  service.value = requestedService;
}

const textFields = [form.elements.ad, form.elements.ilce, form.elements.detay];
for (const field of textFields) {
  field.addEventListener('input', () => field.setCustomValidity(''));
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  for (const field of textFields) {
    field.setCustomValidity(field.value.trim() ? '' : 'Lütfen bu alanı doldurun.');
  }
  if (!form.reportValidity()) return;

  const message = [
    'Merhaba Mehmet, bir iş hakkında görüşmek istiyorum.',
    'Ad soyad: ' + form.elements.ad.value.trim(),
    'İlçe / mahalle: ' + form.elements.ilce.value.trim(),
    'Hizmet: ' + service.selectedOptions[0].textContent,
    'Proje veya iş açıklaması: ' + form.elements.detay.value.trim()
  ].join('\n');
  const chat = new URL(whatsappLink.href);
  chat.searchParams.set('text', message);
  window.location.assign(chat.href);
});

submit.disabled = false;
