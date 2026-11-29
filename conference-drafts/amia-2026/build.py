#!/usr/bin/env python3
"""Render the AMIA 2026 poster and table handout locally. No publishing, inference or remote CI.

python -m pip install -r requirements.txt
python build.py --chromium /usr/bin/chromium
"""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import shutil
from pathlib import Path
import pymupdf as fitz
import qrcode
import qrcode.image.svg
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
REVIEW_PPI = 110      # review copy only; poster-print.pdf keeps the stills as exported
REVIEW_QUALITY = 66
HANDOUT_PPI = 300     # the handout is printed from handout.pdf itself
HANDOUT_QUALITY = 84


def resample(src, dst, ppi, quality):
    """Copy a PDF with every still downsampled to `ppi` at its largest printed width."""
    pdf = fitz.open(src)
    widths = {}
    for sheet in pdf:
        for item in sheet.get_images(full=True):
            for rect in sheet.get_image_rects(item[0]):
                widths[item[0]] = max(widths.get(item[0], 0), rect.width)
    for xref, width in widths.items():
        image = Image.open(io.BytesIO(pdf.extract_image(xref)['image']))
        target = round(width / 72 * ppi)
        if image.width > target:
            image = image.resize((target, round(image.height * target / image.width)), Image.LANCZOS)
        out = io.BytesIO()
        image.convert('L' if image.mode == 'L' else 'RGB').save(out, 'JPEG', quality=quality, optimize=True)
        pdf.update_stream(xref, out.getvalue(), new=True, compress=False)
        pdf.xref_set_key(xref, 'Width', str(image.width))
        pdf.xref_set_key(xref, 'Height', str(image.height))
        pdf.xref_set_key(xref, 'Filter', '/DCTDecode')
        pdf.xref_set_key(xref, 'DecodeParms', 'null')
    pdf.save(dst, garbage=4, deflate=True)
    pdf.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chromium', default=shutil.which('chromium') or shutil.which('google-chrome'))
    args = parser.parse_args()
    urls = json.loads((HERE / 'urls.json').read_text())
    for key, url in urls.items():
        qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=4)
        qr.add_data(url)
        qr.make(fit=True)
        qr.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(HERE / 'assets' / f'qr-{key}.svg')
        qr.make_image(fill_color='black', back_color='white').save(HERE / 'assets' / f'qr-{key}.png')

    report = {'renderer': 'Chromium via Playwright; CSS page size; scale 1', 'documents': {}}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium, headless=True, args=['--no-sandbox'])
        report['chromium_version'] = browser.version
        for stem, inches, pages in [('poster', (36, 36), 1), ('handout', (8.5, 11), 1), ('brochure', (11, 8.5), 2)]:
            page = browser.new_page(viewport={'width': round(inches[0] * 96), 'height': round(inches[1] * 96)}, device_scale_factor=1)
            page.emulate_media(media='print')
            page.goto((HERE / f'{stem}.html').as_uri(), wait_until='networkidle')
            page.evaluate('document.fonts.ready')
            layout = page.evaluate('''() => {
              const pages = [...document.querySelectorAll('[data-page]')], page = pages[0], r = page.getBoundingClientRect();
              const outside = pages.flatMap(pg => { const r = pg.getBoundingClientRect(); return [...pg.querySelectorAll('*')].filter(e => {
                const b = e.getBoundingClientRect();
                return b.width && b.height && (b.left < r.left - .5 || b.right > r.right + .5 || b.top < r.top - .5 || b.bottom > r.bottom + .5);
              }).map(e => ({element: e.tagName, text: e.textContent.trim().slice(0, 100), rect: e.getBoundingClientRect().toJSON()})); });
              const text = pages.flatMap(pg => [...pg.querySelectorAll('*')]).filter(e => [...e.childNodes].some(n => n.nodeType === Node.TEXT_NODE && n.textContent.trim()));
              const images = pages.flatMap(pg => [...pg.querySelectorAll('img')]).map(e => {
                const b = e.getBoundingClientRect();
                const wIn = b.width / 96.0;
                const hIn = b.height / 96.0;
                const src = e.getAttribute('src');
                const isRaster = !src.endsWith('.svg');
                return {
                  src,
                  loaded: e.complete && e.naturalWidth > 0,
                  naturalWidth: e.naturalWidth,
                  naturalHeight: e.naturalHeight,
                  renderedInches: [Math.round(wIn * 1000) / 1000, Math.round(hIn * 1000) / 1000],
                  effectivePpiX: isRaster && wIn > 0 ? Math.round((e.naturalWidth / wIn) * 10) / 10 : null,
                  effectivePpiY: isRaster && hIn > 0 ? Math.round((e.naturalHeight / hIn) * 10) / 10 : null
                };
              });
              return {
                width: r.width,
                height: r.height,
                scrollWidth: page.scrollWidth,
                scrollHeight: page.scrollHeight,
                outside,
                minTextPt: Math.min(...text.map(e => parseFloat(getComputedStyle(e).fontSize) * .75)),
                words: (pages.map(pg => pg.innerText).join(' ').match(/[\\p{L}\\p{N}][\\p{L}\\p{N}’'.×%-]*/gu) || []).length,
                imageAreaShare: Math.round(images.reduce((a, i) => a + i.renderedInches[0] * i.renderedInches[1], 0) / (pages.length * r.width * r.height / 9216) * 1000) / 10,
                images
              };
            }''')
            if layout['outside'] or any(not i['loaded'] for i in layout['images']):
                report['documents'][stem] = layout
                (HERE / 'validation.json').write_text(json.dumps(report, indent=2) + '\n')
                raise RuntimeError(f'{stem}: overflow or missing image; see validation.json')
            page.pdf(path=str(HERE / f'{stem}.pdf'), prefer_css_page_size=True, print_background=True, display_header_footer=False, scale=1)
            page.close()
            if stem == 'poster':
                # poster-print.pdf keeps the stills as exported (not committed: over the repo's 1 MiB guard).
                # poster.pdf is the review copy: same page, stills resampled so it stays under 1 MiB.
                shutil.move(HERE / 'poster.pdf', HERE / 'poster-print.pdf')
                resample(HERE / 'poster-print.pdf', HERE / 'poster.pdf', REVIEW_PPI, REVIEW_QUALITY)
                layout['print_pdf_bytes'] = (HERE / 'poster-print.pdf').stat().st_size
            else:
                # The handout stills are small, so 300 ppi is the print copy and the file stays small.
                full = HERE / f'{stem}-full.pdf'
                shutil.move(HERE / f'{stem}.pdf', full)
                resample(full, HERE / f'{stem}.pdf', HANDOUT_PPI, HANDOUT_QUALITY)
                full.unlink()
            doc = fitz.open(HERE / f'{stem}.pdf')
            assert len(doc) == pages, f'{stem}: expected {pages} page(s), got {len(doc)}'
            dims = [round(doc[0].rect.width, 3), round(doc[0].rect.height, 3)]
            assert all(abs(a - b * 72) < .1 for a, b in zip(dims, inches)), (stem, dims)
            layout['pdf_points'] = dims
            layout['pdf_pages'] = len(doc)
            layout['pdf_bytes'] = (HERE / f'{stem}.pdf').stat().st_size
            layout['pdf_sha256'] = hashlib.sha256((HERE / f'{stem}.pdf').read_bytes()).hexdigest()
            if stem == 'poster':
                # Review image rasterized directly from the final PDF, not an HTML screenshot.
                doc[0].get_pixmap(matrix=fitz.Matrix(1100 / 2592, 1100 / 2592), alpha=False).save(HERE / 'poster-preview.png')
                assert layout['minTextPt'] >= 18, layout['minTextPt']
            elif stem == 'handout':
                doc[0].get_pixmap(matrix=fitz.Matrix(1100 / 792, 1100 / 792), alpha=False).save(HERE / 'handout-preview.png')
                assert layout['minTextPt'] >= 6.5, layout['minTextPt']
            else:
                for index, side in enumerate(['outside', 'inside']):
                    doc[index].get_pixmap(matrix=fitz.Matrix(1400 / 792, 1400 / 792), alpha=False).pil_save(HERE / f'brochure-{side}.jpg', quality=88, optimize=True)
                assert layout['minTextPt'] >= 6.5, layout['minTextPt']
            report['documents'][stem] = layout
        browser.close()
    (HERE / 'validation.json').write_text(json.dumps(report, indent=2) + '\n')
    summary = {}
    for k, v in report['documents'].items():
        ppis = [min(i['effectivePpiX'], i['effectivePpiY']) for i in v['images'] if i['effectivePpiX'] is not None]
        summary[k] = {
            'pdf_points': v['pdf_points'],
            'pdf_pages': v['pdf_pages'],
            'pdf_bytes': v['pdf_bytes'],
            'minTextPt': round(v['minTextPt'], 2),
            'words': v['words'],
            'imageAreaSharePct': v['imageAreaShare'],
            'print_pdf_bytes': v.get('print_pdf_bytes'),
            'minEffectivePpi': min(ppis) if ppis else None,
            'outside': len(v['outside']),
        }
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
