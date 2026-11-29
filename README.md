# mehmetercan.com

## Tamamlanan projeler

`projeler/veri.json` dosyasına yalnızca yayına hazır gerçek projeleri, en yeni proje en üstte olacak şekilde ekleyin. İlk üç proje ana sayfada görünür.

Her proje kaydında `slug`, `ad`, `kategori`, `ozet`, `hakkinda`, `uygulamalar` ve `kapak` alanları bulunur. `slug` adres için küçük Latin harfleri, rakamlar ve kısa çizgiler kullanır. `uygulamalar` bir metin listesidir. `kategori` için şu adreslerden birini kullanın:

- `tasarim-ve-kapsamli-tadilat`
- `ev-yenileme-ve-onarim`
- `mobilya-ve-dekorasyon`

`bilgiler` alanına ilçe gibi paylaşılabilir proje bilgilerini ad ve değer çiftleriyle ekleyebilirsiniz. `oncesi` ile `sonrasi` birlikte girildiğinde karşılaştırma, `galeri` listesi dolu olduğunda galeri görünür.

Projeye ait fotoğrafları yayımlama izniyle `gorseller/projeler/<slug>/` altında saklayın. Uzun kenarı yaklaşık 1.600 pikseli geçmeyecek şekilde, en-boy oranını koruyarak WebP’ye dönüştürün. Her görsel nesnesinde `dosya` (depo köküne göre yol), `alt` (Türkçe açıklama), `genislik` ve `yukseklik` (dosyanın piksel ölçüleri) bulunur. Kapaklar kartta 16:9 oranında kırpılır.

Depo kökünde `python3 projeler/olustur.py` çalıştırın. Ana sayfadaki vitrin, proje listesi, detay sayfaları ve sitemap güncellenir. Veri, görseller ve üretilen HTML ile sitemap değişikliklerini birlikte commit edin. Yayın sunucusu statik dosyaları sunar.

## İletişim numarası

Telefon değiştiğinde `iletisim-olustur.py` dosyasındaki `PHONE` değerini güncelleyin ve `python3 iletisim-olustur.py` çalıştırın. Telefon ve WhatsApp bağlantıları tüm sayfalarda güncellenir. Form, mesaj taslağını aynı WhatsApp bağlantısı üzerinden açar.
