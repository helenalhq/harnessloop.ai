"""Business service discovery, localized funnel, and safe preview/production contracts."""
from pathlib import Path
import re, json
from xml.etree import ElementTree as ET
routes=('ai-agent-workflow-automation','agent-harness-evaluation-reliability')
root=Path('dist')
def hrefs(html):
    return set(re.findall(r'href="([^"]+)"', html))
for lang,base in [('en','/en/'),('zh','/')]:
    home=(root/lang/'index.html').read_text()
    contact=(root/(base+'contact/').lstrip('/')/'index.html').read_text()
    cta=base+'contact/#workflow-diagnosis'
    assert 'id="hl-service-choices"' in home, 'Homepage must offer the two services'
    assert all(base+slug+'/' in hrefs(home) for slug in routes)
    assert cta in hrefs(home)
    assert 'id="workflow-diagnosis"' in contact.lower()
    assert ('paid diagnostic' if lang=='en' else '付费诊断') in contact.lower()
    assert 'id="freight-assessment"' in contact.lower()
    for slug in routes:
        page=(root/(base+slug).lstrip('/')/'index.html').read_text()
        assert page.count('<h1')==1
        assert 'rel="canonical" href="https://harnessloop.ai'+base+slug+'/"' in page
        assert cta in hrefs(page)
        assert ('Synthetic example' if lang=='en' else '合成示例') in page
        assert ('Acceptance criteria' if lang=='en' else '验收标准') in page
        assert 'id="service-deliverables"' in page
        graph=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',page).group(1))['@graph']
        assert graph[-1]['mainEntity']['@type']=='Service' and 'offers' not in graph[-1]['mainEntity']
        assert base+('agent-harness-evaluation-reliability' if slug==routes[0] else routes[0])+'/' in hrefs(page)
        assert 'https://harnessloop.ai'+base+slug+'/' in (root/'sitemap.xml').read_text()
    for slug in ('freight-email-automation','shipment-exception-management','freight-morning-brief','freight-email-triage','last-free-day-checker'):
        page=(root/(base+slug).lstrip('/')/'index.html').read_text()
        assert cta in hrefs(page), (lang,slug,'missing diagnostic route')
        assert base+'contact/#freight-assessment' in hrefs(page), (lang,slug,'lost existing freight funnel')
print('PASS bilingual service pages, two home entry points, clear diagnostic stages, preserved freight offers and safe schema')
