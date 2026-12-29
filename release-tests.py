import os, subprocess, tempfile, shutil
from pathlib import Path
from urllib.parse import urlsplit
from urllib.robotparser import RobotFileParser
from xml.etree import ElementTree as ET
source=Path(__file__).parent
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)/'site'; shutil.copytree(source,p,ignore=shutil.ignore_patterns('.git','node_modules','__pycache__'))
 for env,expected in [({},False),({'SITE_ENV':'production'},True),({'SITE_ENV':'production','VERCEL_ENV':'preview'},False),({'VERCEL_ENV':'development'},False),({'VERCEL_ENV':'production'},True)]:
  clean={k:v for k,v in os.environ.items() if k not in ('SITE_ENV','VERCEL_ENV','LEAD_INTAKE_ENABLED')};clean.update(env)
  subprocess.run(['python3','build.py'],cwd=p,env=clean,check=True)
  contact=(p/'dist/contact/index.html').read_text()
  assert 'data-enabled="1"' not in contact and 'src="/assets/intake.js"' not in contact
  if env.get('VERCEL_ENV')=='preview':
   assert 'data-enabled="0"' in contact and '收件尚未连接' in contact
  else:
   assert '<form' not in contact
  for lang,privacy_path in [('en','en/privacy'),('zh','privacy')]:
   privacy=(p/f'dist/{privacy_path}/index.html').read_text()
   assert 'GitHub' in privacy and 'Vercel Web Analytics' in privacy
   assert ('session storage' if lang=='en' else '会话存储') in privacy
   assert ('30 minutes' if lang=='en' else '30 分钟') in privacy
   assert 'does not include analytics' not in privacy and '没有接入分析追踪' not in privacy
   landing=(p/f'dist/{lang}/index.html').read_text()
   assert 'https://github.com/helenalhq/media/releases/download/' in landing
   assert f'/freight-brief-{lang}.mp4' in landing
  home=(p/'dist/index.html').read_text()
  for page in (p/'dist').rglob('*.html'):
   html=page.read_text()
   count=html.count('src="/assets/analytics.js"')
   assert count == int(expected and page.name == 'index.html'), (env, page, count)
   assert '/_vercel/insights/' not in html, 'Only the analytics loader should load the provider script'
  assert ('name="robots" content="index,follow"' in home)==expected, f'Wrong indexing policy: {env}'
  robots=(p/'dist/robots.txt').read_text().splitlines()
  assert ('Disallow: /' in robots) != expected
  if expected:
   assert 'Allow: /' in robots and 'Disallow: /api/' in robots and 'Sitemap: https://harnessloop.ai/sitemap.xml' in robots
   parser=RobotFileParser();parser.parse(robots)
   for crawler in ('OAI-SearchBot','Googlebot','*'):
    assert parser.can_fetch(crawler,'https://harnessloop.ai/en/ai-workflow-diagnosis/')
    assert not parser.can_fetch(crawler,'https://harnessloop.ai/api/leads/')
  for prefix in ('','en/'):
   for slug in ('','how-it-works/','data-factory/','contact/','research/','privacy/','faq/','solutions/','demo/','freight-assistant/','freight-email-automation/','shipment-exception-management/','last-free-day-checker/','freight-email-triage/','freight-morning-brief/','ai-agent-workflow-automation/','agent-harness-evaluation-reliability/','ai-workflow-diagnosis/'):
    html=(p/f'dist/{prefix}{slug}index.html').read_text()
    assert 'rel="canonical"' in html and 'hreflang="zh-CN"' in html and 'hreflang="en"' in html
    assert 'property="og:title"' in html and 'name="twitter:card"' in html
    assert '开发预览' not in html and 'Development preview' not in html
  locations = [element.text for element in ET.parse(p/'dist/sitemap.xml').getroot().iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
  assert len(locations) == (36 if expected else 34) and len(set(locations)) == len(locations)
  assert 'https://harnessloop.ai/' not in locations
  for loc in locations:
   path = urlsplit(loc).path.strip('/')
   html = (p/'dist'/path/'index.html').read_text()
   assert f'rel="canonical" href="{loc}"' in html
   assert ('name="robots" content="index,follow"' in html) == expected
  for slug, other in [('solutions/', 'en/solutions/'), ('en/solutions/', 'solutions/')]:
   html=(p/f'dist/{slug}index.html').read_text()
   assert f'<link rel="canonical" href="https://harnessloop.ai/{slug}">' in html
   assert f'href="https://harnessloop.ai/{other}"' in html
   assert ('name="robots" content="index,follow"' in html) == expected
   assert (f'https://harnessloop.ai/{slug}' in locations) == expected
  assert (p/'dist/404.html').exists()
 # The enabled inquiry form and the local-only draft share the contact page.
 enabled_env = {**os.environ, 'VERCEL_ENV': 'preview', 'LEAD_INTAKE_ENABLED': '1'}
 subprocess.run(['python3','build.py'],cwd=p,env=enabled_env,check=True)
 for prefix in ('','en/'):
  contact=(p/f'dist/{prefix}contact/index.html').read_text()
  for marker in ('data-enabled="1"', 'src="/assets/intake.js"', 'id="brief-form"', 'id="contact-email"'):
   assert marker in contact, f'{prefix}contact is missing {marker} with inquiry intake enabled'
print('PASS release: safe no-JS contact, five environment modes, production-only analytics, 36 SEO routes, sitemap and 404')
