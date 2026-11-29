"""Generate static project pages, the home showcase and project sitemap entries."""
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / 'projeler'
SITE = 'https://mehmetercan.com/'
START = '<!-- Proje vitrini başlangıcı -->'
END = '<!-- Proje vitrini sonu -->'
GENERATED = '<!-- projeler/olustur.py tarafından oluşturuldu. -->'
CATEGORIES = {
    'tasarim-ve-kapsamli-tadilat': 'Tasarım ve Kapsamlı Tadilat',
    'ev-yenileme-ve-onarim': 'Ev Yenileme ve Onarım',
    'mobilya-ve-dekorasyon': 'Mobilya ve Dekorasyon',
}


def photo_markup(photo, prefix):
    asset = Path(photo['dosya'])
    if not asset.is_relative_to('gorseller/projeler') or '..' in asset.parts:
        raise ValueError(f'Proje görseli gorseller/projeler altında olmalı: {asset}')
    if not (ROOT / asset).is_file() or asset.suffix != '.webp':
        raise ValueError(f'WebP görseli bulunamadı: {asset}')
    width, height = photo['genislik'], photo['yukseklik']
    alt = photo['alt'].strip()
    if not alt or type(width) is not int or type(height) is not int or min(width, height) < 1:
        raise ValueError(f'Görselin alt metnini ve piksel ölçülerini girin: {asset}')
    return (f'<img class="project-image" src="{prefix}{quote(asset.as_posix())}" '
            f'width="{width}" height="{height}" loading="lazy" decoding="async" alt="{escape(alt)}">')


def card(project, prefix, level):
    category = project['kategori']
    title = escape(project['ad'])
    return f'''<article class="project-card" data-proje-kategorisi="{category}">
  {photo_markup(project['kapak'], prefix)}
  <div class="project-card-body">
    <p>{CATEGORIES[category]}</p>
    <h{level}>{title}</h{level}>
    <p>{escape(project['ozet'])}</p>
  </div>
  <a class="button compact" href="{prefix}projeler/{project['slug']}/" aria-label="Projeyi incele · {title}">Projeyi incele</a>
</article>'''


def page(home, prefix, path, title, description, body, script=''):
    header = home[home.index('  <a class="skip"'):home.index('  <main')]
    footer = home[home.index('  <footer>'):home.index('</body>')]
    navigation = {'./': prefix, **{f'#{key}': f'{prefix}#{key}' for key in ('hizmetler', 'hakkimda', 'surec', 'iletisim')}}
    for target, replacement in navigation.items():
        header = header.replace(f'href="{target}"', f'href="{replacement}"')
        footer = footer.replace(f'href="{target}"', f'href="{replacement}"')
    header = header.replace('src="mehmet-ercan-logo.png"', f'src="{prefix}mehmet-ercan-logo.png"')
    return f'''<!doctype html>
{GENERATED}
<html lang="tr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | Mehmet Ercan</title>
  <meta name="description" content="{escape(description)}">
  <link rel="canonical" href="{SITE}{path}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="tr_TR">
  <meta property="og:title" content="{escape(title)} | Mehmet Ercan">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:url" content="{SITE}{path}">
  <link rel="stylesheet" href="{prefix}site.css">
  <link rel="stylesheet" href="{prefix}projeler/projeler.css">
{script}</head>
<body>
{header}  <main class="projects-page wrap" id="icerik">
{body}
  </main>
{footer}</body>
</html>
'''


def detail(home, project):
    title = project['ad']
    category = project['kategori']
    applications = ''.join(f'<li>{escape(item)}</li>' for item in project['uygulamalar'])
    facts = {'Hizmet kategorisi': CATEGORIES[category], **project.get('bilgiler', {})}
    fact_items = ''.join(f'<div><dt>{escape(key)}</dt><dd>{escape(value)}</dd></div>' for key, value in facts.items())
    comparison = ''
    if project.get('oncesi') and project.get('sonrasi'):
        comparison = f'''
    <section aria-labelledby="karsilastirma">
      <h2 id="karsilastirma">Öncesi ve sonrası</h2>
      <div class="project-photos">
        <figure>{photo_markup(project['oncesi'], '../../')}<figcaption>Öncesi</figcaption></figure>
        <figure>{photo_markup(project['sonrasi'], '../../')}<figcaption>Sonrası</figcaption></figure>
      </div>
    </section>'''
    gallery = ''
    if project.get('galeri'):
        photos = '\n        '.join(photo_markup(photo, '../../') for photo in project['galeri'])
        gallery = f'''
    <section aria-labelledby="galeri">
      <h2 id="galeri">Fotoğraf galerisi</h2>
      <div class="project-photos">
        {photos}
      </div>
    </section>'''
    body = f'''    <a class="text-link" href="../">← Tüm projeler</a>
    <h1>{escape(title)}</h1>
    <p>{escape(project['ozet'])}</p>
    <figure class="project-cover">{photo_markup(project['kapak'], '../../')}</figure>
    <section aria-labelledby="proje-hakkinda">
      <h2 id="proje-hakkinda">Proje hakkında</h2>
      <p>{escape(project['hakkinda'])}</p>
    </section>
    <section aria-labelledby="uygulamalar">
      <h2 id="uygulamalar">Yapılan uygulamalar</h2>
      <ul>{applications}</ul>
    </section>{comparison}{gallery}
    <section aria-labelledby="proje-bilgileri">
      <h2 id="proje-bilgileri">Proje bilgileri</h2>
      <dl class="project-facts">{fact_items}</dl>
    </section>
    <a class="button" href="../../?hizmet={category}#iletisim">Benzer bir proje için iletişime geçin</a>'''
    return page(home, '../../', f"projeler/{project['slug']}/", title, project['ozet'], body)


def generate():
    projects = json.loads((PROJECTS / 'veri.json').read_text())
    home_path = ROOT / 'index.html'
    home = home_path.read_text()
    details = {}
    for project in projects:
        slug = project['slug']
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug) or slug in details:
            raise ValueError(f'Geçersiz veya yinelenen proje adresi: {slug}')
        if not all(project[key].strip() for key in ('ad', 'ozet', 'hakkinda')) or not project['uygulamalar']:
            raise ValueError(f'Proje metinleri ve uygulamaları gerekli: {slug}')
        details[slug] = detail(home, project)

    featured = '\n'.join(card(project, '', 3) for project in projects[:3])
    showcase_content = (f'<div class="projects-grid">{featured}</div>' if featured else
                        '<p class="projects-empty">Yayımlanmış proje bulunmuyor.</p>')
    showcase = f'''{START}
    <section class="projects-home" id="projeler" aria-labelledby="projeler-baslik">
      <div class="wrap">
        <h2 id="projeler-baslik">Tamamlanan Projeler</h2>
        {showcase_content}
        <a class="button compact" href="projeler/">Tüm projeleri incele</a>
      </div>
    </section>
    {END}'''
    before, marked = home.split(START, 1)
    _, after = marked.split(END, 1)

    listing = '    <h1>Tamamlanan Projeler</h1>'
    script = ''
    if projects:
        options = ''.join(f'<option value="{key}">{label}</option>' for key, label in CATEGORIES.items())
        cards = '\n'.join(card(project, '../', 2) for project in projects)
        listing += f'''
    <div class="projects-filter" id="proje-filtreleri" hidden>
      <label for="kategori">Hizmet kategorisi</label>
      <select id="kategori"><option value="">Tüm hizmetler</option>{options}</select>
    </div>
    <p id="proje-filtre-sonuc" role="status"></p>
    <div class="projects-grid">{cards}</div>'''
        script = '  <script src="filtre.js" defer></script>\n'
    else:
        listing += '\n    <p>Yayımlanmış proje bulunmuyor.</p>'

    sitemap_path = ROOT / 'sitemap.xml'
    sitemap = re.sub(r'  <url><loc>https://mehmetercan\.com/projeler/[^<]*</loc></url>\n', '', sitemap_path.read_text())
    urls = ['projeler/', *(f'projeler/{slug}/' for slug in details)]
    entries = ''.join(f'  <url><loc>{SITE}{path}</loc></url>\n' for path in urls)

    home_path.write_text(before + showcase + after)
    (PROJECTS / 'index.html').write_text(page(
        home, '../', 'projeler/', 'Tamamlanan Projeler',
        'Mehmet Ercan’ın tasarım, tadilat, ev yenileme, mobilya ve dekorasyon alanındaki tamamlanan projelerini inceleyin.',
        listing, script,
    ))
    for slug, html in details.items():
        output = PROJECTS / slug / 'index.html'
        output.parent.mkdir(exist_ok=True)
        output.write_text(html)
    for output in PROJECTS.glob('*/index.html'):
        if output.parent.name not in details and GENERATED in output.read_text():
            output.unlink()
    sitemap_path.write_text(sitemap.replace('</urlset>', entries + '</urlset>'))


if __name__ == '__main__':
    generate()
