from html.parser import HTMLParser
import csv
from pathlib import Path
import json
import re

class Parsed(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.text = path.read_text()
        self.links = []
        self.attrs = {}
        self.feed(self.text)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'a':
            self.links.append(a.get('href', ''))
        if tag == 'link':
            self.attrs[a.get('hreflang', a.get('rel'))] = a.get('href')

guides = ('freight-email-automation', 'shipment-exception-management')
site = 'https://harnessloop.ai'
for lang, prefix, title in [('zh', '/', '货代智能助手'), ('en', '/en/', 'AI Assistant for Freight Forwarders')]:
    paths = [prefix + slug + '/' for slug in ('freight-assistant', *guides)]
    product, *pages = [Parsed(Path('dist')/p.lstrip('/')/'index.html') for p in paths]
    assert re.search(r'<h1[^>]*>\s*' + re.escape(title) + r'\s*</h1>', product.text), lang
    seo_title = 'AI Logistics Operations Assistant for Freight Forwarders' if lang == 'en' else title
    assert seo_title in product.text.split('</title>', 1)[0], lang
    assert ('另行评估' if lang == 'zh' else 'assessed separately') in product.text, lang
    assert len(re.findall(r'<details class="hl-freight-faq-item"', product.text)) == 4, lang
    assert all(p in product.links for p in paths[1:]), lang
    graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', product.text).group(1))['@graph']
    service = graph[-1]['mainEntity']
    assert service['@type'] == 'Service' and service['name'] == title
    assert service['offers']['price'] == 2500 and service['offers']['priceCurrency'] == 'USD'
    assert service['offers']['url'] == site + paths[0] + '#freight-plan'
    assert 'checkout' not in json.dumps(service)
    home_path = Path('dist/zh/index.html' if lang == 'zh' else 'dist/en/index.html')
    assert paths[0] in Parsed(home_path).links
    filename = f'/assets/import-morning-brief-{lang}.csv'
    for page, path, slug in zip(pages, paths[1:], guides):
        assert page.attrs['canonical'] == site + path
        assert page.attrs['zh-CN'] == site + '/' + slug + '/'
        assert page.attrs['en'] == site + '/en/' + slug + '/'
        assert paths[0] in page.links and paths[0] + '#freight-plan' in page.links
        assert any(h.startswith('https://') for h in page.links)
        assert page.text.count('<h1') == 1
        assert filename in page.links and f'href="{filename}" download' in page.text
        assert prefix + 'contact/#freight-assessment' in page.links
        assert ('src="/assets/freight-practice.js"' in page.text) == (slug == guides[0])
        article = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', page.text).group(1))['@graph'][-1]['mainEntity']
        assert f'<time datetime="{article["dateModified"]}">' in page.text
    matching, exceptions = pages
    assert matching.text.count('<details class="mail-key">') == 3
    assert matching.text.count('class="mail-answer"') == 3
    assert re.findall(r'data-answer="(\d)"', matching.text) == ['1', '2', '0']
    assert paths[2] + '#dispatch-check' in matching.links
    assert paths[1] + '#practice' in product.links
    with (Path('dist') / filename.lstrip('/')).open(encoding='utf-8-sig', newline='') as file:
        header, *rows = csv.reader(file)
    assert len(rows) == 4 and all(len(row) == len(header) == 13 for row in rows)
    assert [row[3] for row in rows] == ['BOX-A', 'BOX-B', 'BOX-C', '']
    assert rows[0][1:3] == rows[1][1:3] and rows[0][4] == rows[1][4]
    assert rows[0][5] and not rows[1][5] and not any(rows[-1][1:4])
    assert all(rows[0][i] in exceptions.text for i in (2, 3, 4, 5))
    assert not any(cell.startswith(('=', '+', '-', '@')) for row in rows for cell in row)
    assert all(site+p in Path('dist/sitemap.xml').read_text() for p in paths)
print('PASS freight discovery: bilingual positioning, scope, two linked guides, business offer and discovery metadata')

for prefix, home in [('/', 'zh'), ('/en/', 'en')]:
    def load_page(slug):
        return Parsed(Path('dist') / (prefix + slug).lstrip('/') / 'index.html')
    assess = prefix + 'contact/#freight-assessment'
    offer = prefix + 'freight-assistant/#freight-plan'
    guide_paths = [prefix + slug + '/' for slug in guides]
    home_page = Parsed(Path('dist') / home / 'index.html')
    case = home_page.text.split('id="hl-case-freight"', 1)[1].split('</article>', 1)[0]
    assert all(f'href="{path}"' in case for path in guide_paths), prefix
    assert '{mail}' not in case and '{check}' not in case
    assert all(prefix + 'demo/' in load_page(slug).links for slug in guides)
    product = load_page('freight-assistant')
    assert prefix + 'solutions/' in product.links
    assert guide_paths[0] in product.text.split('id="hl-freight-workflow"', 1)[0]
    walkthrough = home_page.text.split('id="walkthrough"', 1)[1].split('</section>', 1)[0]
    assert f'href="{assess}"' in walkthrough, (prefix, 'home video lost freight enquiry route')
    assert prefix + 'contact/' in home_page.links, (prefix, 'generic contact must still work')
    demo_final = load_page('demo').text.split('<section class="hl-demo-final"', 1)[1].split('</section>', 1)[0]
    assert all(f'href="{href}"' in demo_final for href in (assess, offer)), (prefix, 'demo must qualify and route new enquiries')
    assert guide_paths[0] in load_page('demo').links, prefix
    assert all(path in load_page('research').links for path in guide_paths), prefix
    product_preview = load_page('freight-assistant').text.split('id="freight-preview"', 1)[1].split('</section>', 1)[0]
    assert f'href="{guide_paths[1]}"' in product_preview, prefix
    assert guide_paths[1] in load_page(guides[0]).links and guide_paths[0] in load_page(guides[1]).links, prefix
    guide = load_page(guides[1])
    assert 'Last Free Day (LFD)' in guide.text, prefix
    assert 'https://losangeles.trapac.com/appointment-policy/' in guide.links, prefix
    assert 'https://help.terminal49.com/articles/8676150765-estimated-last-free-day' in guide.links, prefix
print('PASS qualified freight entry from both locales, related guides, and sourced LFD example')

for prefix, home in [('/', 'zh'), ('/en/', 'en')]:
    home_page = Parsed(Path('dist') / home / 'index.html')
    main_hero = home_page.text.split('class="wrap landing landing-hero"', 1)[1].split('</section>', 1)[0]
    generic = '企业 AI 助手定制' if home == 'zh' else 'Custom AI assistants'
    assert generic in re.search(r'<h1[^>]*>(.*?)</h1>', main_hero).group(1), home
    assert f'class="primary-action" href="{prefix}contact/#workflow-diagnosis"' in main_hero, home
    assert f'href="{prefix}demo/#hl-demo-act-2"' in main_hero, home
    assert 'id="hl-demo-act-2"' in load_page('demo').text
    solutions = Parsed(Path('dist') / (prefix+'solutions/').lstrip('/') / 'index.html')
    assert prefix + 'contact/#contact-email' in solutions.links, home
    assert '部署企业 AI 助手' in solutions.text if home == 'zh' else 'deploy custom AI assistants' in solutions.text
    assert {'hl-sample-freight','hl-sample-medical'} <= set(re.findall(r'id="([^"]+)"', solutions.text)), home
print('PASS industry-neutral audience and contact on home/solutions; both examples still available')
