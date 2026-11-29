const form = document.querySelector('#is-talebi');
const service = document.querySelector('#hizmet');
const message = document.querySelector('#mesaj');
const status = document.querySelector('#durum');

const requestedService = new URLSearchParams(window.location.search).get('hizmet');
if (requestedService && Array.from(service.options).some((option) => option.value === requestedService)) {
  service.value = requestedService;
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
    'Hizmet: ' + service.selectedOptions[0].textContent,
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
