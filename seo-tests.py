"""Verify the rendered site, including links that point to another locale or a section."""
from html import unescape
from pathlib import Path
from urllib.parse import urljoin, urlsplit
import json
import re

from freight_guides import GUIDES, TOPICS as GUIDE_TOPICS
from release import ORIGIN, TITLES
from seo import FAQ, TOPICS

root = Path('dist')
pages = {}
titles, descriptions, images = set(), set(), set()
for lang in ('zh', 'en'):
    for slug in TITLES:
        path = ('/en/' if lang == 'en' else '/') + slug + '/' if slug else f'/{lang}/'
        html = (root / path.lstrip('/') / 'index.html').read_text()
        head, body = html.split('</head>')
        canonical = ORIGIN + path
        title = unescape(re.search(r'<title>(.*?)</title>', head).group(1))
        assert title.count('HarnessLoop') == 1, (path, title)
        metadata = {k: unescape(v) for k, v in re.findall(r'<meta (?:name|property)="([^"]+)" content="([^"]*)"', head)}
        alternates = dict(re.findall(r'hreflang="([^"]+)" href="([^"]+)"', head))
        assert f'<link rel="canonical" href="{canonical}">' in head, path
        assert alternates['x-default'] == alternates['en'], path
        assert alternates['en' if lang == 'en' else 'zh-CN'] == canonical, path
        graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', head).group(1))['@graph']
        assert len(graph) == 3, path
        org, web, page = graph
        assert org['name'] == 'HarnessLoop' and web['publisher']['@id'] == org['@id'], path
        assert page['isPartOf']['@id'] == web['@id'], path
        assert page['url'] == metadata['og:url'] == canonical, path
        assert page['name'] == metadata['og:title'] == metadata['twitter:title'] == title, path
        assert page['description'] == metadata['og:description'] == metadata['twitter:description'] == metadata['description'], path
        image = metadata['og:image']
        assert image == page['image'] == metadata['twitter:image'], path
        assert metadata['twitter:card'] == 'summary_large_image', path
        assert metadata['og:image:alt'] == metadata['twitter:image:alt'] and TITLES[slug][lang == 'en'] in metadata['og:image:alt']
        assert image.startswith(ORIGIN + '/assets/share/'), path
        jpeg = (root / urlsplit(image).path.lstrip('/')).read_bytes()
        assert jpeg.startswith(b'\xff\xd8') and len(jpeg) > 1000, image
        assert metadata['og:image:width'] == '1200' and metadata['og:image:height'] == '630', path
        titles.add(title)
        images.add(image)
        descriptions.add(metadata['description'])
        headings = [int(n) for n in re.findall(r'<h([1-6])\b', body)]
        assert headings[0] == 1 and headings.count(1) == 1, path
        assert all(b <= a+1 for a, b in zip(headings, headings[1:])), (path, headings)
        ids = re.findall(r'\sid="([^"]+)"', body)
        assert len(ids) == len(set(ids)), (path, 'duplicate ID')
        pages[canonical] = (alternates, set(ids), re.findall(r'<a\b[^>]*\bhref="([^"]+)"', body))
        if slug == 'faq':
            assert page['@type'] == 'FAQPage' and len(page['mainEntity']) == len(FAQ[lang])
            for key, (q, a), entity in zip(TOPICS, FAQ[lang], page['mainEntity']):
                assert 'faq-' + key in ids and entity['url'] == canonical + '#faq-' + key
                section = unescape(body.split(f'id="faq-{key}"')[1].split('</details>')[0])
                assert f'<summary>{q}</summary><p>{a}</p>' in section and entity['name'] == q
                assert entity['acceptedAnswer']['text'] == a
        if slug in GUIDES:
            article = page['mainEntity']
            assert article['@type'] == 'Article' and metadata['og:type'] == 'article'
            assert article['author']['@id'] == org['@id']
            assert article['headline'] in unescape(body) and article['description'] in unescape(body)
            assert article['citation'] and all(f'href="{url}"' in body for url in article['citation'])
            assert len(GUIDE_TOPICS[slug]) == len(GUIDES[slug][lang][2])
            assert all('guide-' + topic in ids for topic in GUIDE_TOPICS[slug])
            crumbs = page['breadcrumb']['itemListElement']
            assert crumbs[-1]['item'] == canonical
            assert all(c['name'] in unescape(body) for c in crumbs)
        if not slug:
            assert page['mainEntity']['@type'] == 'Service' and 'offers' not in page['mainEntity']
        assert '只有 30 天' not in body and 'A 30-day window to dispute' not in body

assert len(pages) == len(images) == len(titles) == len(descriptions) == 28
fragments = 0
for url, (alternates, ids, links) in pages.items():
    for locale in ('zh-CN', 'en'):
        assert pages[alternates[locale]][0] == alternates, (url, 'nonreciprocal hreflang')
    for href in links:
        dest = urlsplit(urljoin(url, href))
        if dest.hostname != urlsplit(ORIGIN).hostname or dest.path.startswith('/assets/'):
            continue
        assert ORIGIN + dest.path in pages, (url, href)
        if dest.fragment:
            assert dest.fragment in pages[ORIGIN + dest.path][1], (url, href, 'missing anchor')
            fragments += 1
assert 'location.replace' not in (root/'assets/language.js').read_text()
print(f'PASS SEO: {len(pages)} pages, {fragments} section links, locale pairs, headings, share cards and visible structured data')
