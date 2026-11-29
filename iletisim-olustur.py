"""Update static contact links, then regenerate project pages."""
from pathlib import Path
import re
import subprocess
import sys

PHONE = '0541 401 07 15'
ROOT = Path(__file__).resolve().parent


def update_links(page):
    international = '+90' + ''.join(PHONE.split())[1:]
    links = {
        'number': f'tel:{international}',
        'tel': f'tel:{international}',
        'whatsapp': f'https://wa.me/{international[1:]}',
    }
    markup = page.read_text()
    markup = re.sub(
        r'href="[^"]*" data-contact="(number|tel|whatsapp)"',
        lambda match: f'href="{links[match[1]]}" data-contact="{match[1]}"',
        markup,
    )
    markup = re.sub(r'(?<=data-contact="number">)[^<]*', PHONE, markup)
    page.write_text(markup)


if __name__ == '__main__':
    for page in [ROOT / 'index.html', *ROOT.glob('hizmetler/*/index.html')]:
        update_links(page)
    subprocess.run([sys.executable, str(ROOT / 'projeler/olustur.py')], check=True)
