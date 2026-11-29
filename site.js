const form = document.querySelector('#is-talebi');
const service = document.querySelector('#hizmet');
const message = document.querySelector('#mesaj');
const status = document.querySelector('#durum');

for (const link of document.querySelectorAll('[data-service]')) {
  link.addEventListener('click', () => {
    service.value = link.dataset.service;
    service.focus({ preventScroll: true });
  });
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  const district = form.elements.ilce.value.trim();
  const details = form.elements.detay.value.trim();
  if (!details) {
    form.elements.detay.focus();
    status.textContent = 'Yapılacak işi birkaç kelimeyle anlat.';
    return;
  }
  message.value = [
    'Merhaba Mehmet, evimdeki bir iş için görüşmek istiyorum.',
    'Hizmet: ' + service.value,
    district && 'İlçe: ' + district,
    'İşin detayı: ' + details
  ].filter(Boolean).join('\n');
  document.querySelector('#mesaj-alani').hidden = false;
  message.focus();
  status.textContent = 'Mesaj hazır.';
});

document.querySelector('#kopyala').addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(message.value);
    status.textContent = 'Mesaj kopyalandı.';
  } catch {
    message.focus();
    message.select();
    status.textContent = 'Mesaj seçildi. Cihazının kopyalama komutunu kullanabilirsin.';
  }
});
