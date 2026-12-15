from html.parser import HTMLParser
from pathlib import Path

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links = [], []
        self.feed(Path(path).read_text())
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a":
            self.links.append(a.get("href", ""))

for prefix, report_path in (("", "sample-brief-zh.pdf"), ("en/", "sample-brief.pdf")):
    p = 'dist/' + prefix + 'freight-assistant/index.html'
    page = Page(p)
    assert {'freight-preview', 'freight-pilot', 'hl-freight-workflow'} <= set(page.ids), p
    assert all(page.ids.count(anchor) == 1 for anchor in ('freight-preview', 'freight-pilot', 'hl-freight-workflow')), p
    assert page.links.count('/'+prefix+'contact/#freight-assessment') == 3, p
    html = Path(p).read_text()
    proof = html.split('id="freight-preview"', 1)[1].split('</section>', 1)[0]
    assert f'href="/{prefix}contact/#freight-assessment"' in proof, p
    assert all(term in proof for term in (('A 柜', '码头堆存免费期', 'B 柜截止不变', '仍未放行', '不推定船司的免堆截止已变更', '提柜预约') if not prefix else ('Container A', 'Terminal storage free time', 'B’s deadline stays the same', 'still on hold', 'does not assume the carrier’s last free day changed', 'pickup appointment'))), p
    assert '/assets/'+report_path in page.links and (Path('dist/assets')/report_path).is_file(), p
    assert '#hl-freight-workflow' in page.links
    assert 'href="/' + ('freight-assistant/' if prefix else 'en/freight-assistant/') + '"' in Path(p).read_text(), p
print('Freight product page: bilingual pilot, evidence, walkthrough, sample PDFs and contact verified')
for lang in ('zh', 'en'):
    prefix = 'en/' if lang == 'en' else ''
    html = Path('dist/'+prefix+'freight-assistant/index.html').read_text()
    p = Page('dist/'+prefix+'freight-assistant/index.html')
    assert '<p class="hl-freight-short-price"><strong>US$2,500</strong>' in html
    assert '<p class="hl-freight-amount"><strong>US$2,500</strong>' in html
    assert p.ids.count('freight-plan') == 1 and '#freight-plan' in p.links, lang
    contact = 'dist/'+prefix+'contact/index.html'
    c = Page(contact)
    assert c.ids.count('freight-assessment') == 1 and 'brief-form' in c.ids, lang
    assert 'mailto:contact@harnessloop.ai' in c.links, lang
    assert 'data-freight-note' in Path(contact).read_text(), lang
    assert not any('checkout' in a or 'creem.io' in a for a in p.links), lang
print('Standard commercial offer: bilingual fixed price, scoping before payment and existing contact path verified')
