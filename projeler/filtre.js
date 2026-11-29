const filters = document.querySelector('#proje-filtreleri');
const cards = [...document.querySelectorAll('[data-proje-kategorisi]')];
const empty = document.querySelector('#proje-filtre-sonuc');

filters.hidden = false;
filters.addEventListener('change', (event) => {
  const selected = event.target.value;
  for (const card of cards) {
    card.hidden = Boolean(selected) && card.dataset.projeKategorisi !== selected;
  }
  empty.textContent = cards.every((card) => card.hidden)
    ? 'Bu kategoride yayımlanmış proje bulunmuyor.'
    : '';
});
