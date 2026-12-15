"""Bilingual, keyboard-operable freight preview for the homepage."""
from html import escape


CONTENT = {
    'zh': {
        'category': '哈洛智能 · 业务流程自动化',
        'title': ('企业 AI 助手定制', '从一个流程开始'),
        'tagline': 'AI 写初稿，你做决定。', 'discuss': '聊聊你的业务需求',
        'intro': '对接你现有的系统，把一项业务跑通，再部署到你选定的环境。助手核对资料、整理待办，你保留关键审批；改进先验证，再上线。',
        'open_demo': '体验货代示例', 'see_work': '看业务示例',
        'sample': '合成示例', 'preview': '货代跟进', 'subject': '客户想确认开船日期',
        'tabs': (
            ('来源', '船公司尚未确认船期。客户来信询问这票货的预计开船时间。'),
            ('草稿', '“我们正在与船公司核实开船时间，确认后会第一时间回复您。”'),
            ('复核', '日期仍待确认。你可以修改、批准或退回这封草稿。'),
        ),
        'unsent': '待人工审批', 'preview_label': '查看这封回复的来源、草稿和复核说明',
    },
    'en': {
        'category': 'HarnessLoop · AI workflow automation',
        'title': ('Custom AI assistants', 'for your workflows'),
        'tagline': 'AI drafts. You decide.', 'discuss': 'Discuss your workflow',
        'intro': 'Connect your existing systems, get one workflow working, then deploy it in an environment you choose. Your assistant checks records and flags exceptions. Your team approves key actions and reviews changes before release.',
        'open_demo': 'Try the freight demo', 'see_work': 'See examples',
        'sample': 'Synthetic example', 'preview': 'Freight follow-up', 'subject': 'A customer needs a departure date',
        'tabs': (
            ('Source', 'The customer asks when the shipment will leave. The carrier has yet to confirm a departure date.'),
            ('Draft', '“We’re checking the departure date with the carrier and will update you as soon as it’s confirmed.”'),
            ('Review', 'The date is still open. You can edit, approve or decline the draft before a reply goes out.'),
        ),
        'unsent': 'Awaiting review', 'preview_label': 'Explore the source, draft and review for this reply',
    },
}


def preview(c):
    choices = []
    panels = []
    for key, (label, detail) in zip(('source', 'draft', 'review'), c['tabs']):
        checked = ' checked' if key == 'draft' else ''
        choices.append(f'<label><input type="radio" name="preview" value="{key}" aria-controls="preview-{key}" aria-describedby="preview-{key}"{checked}><span>{label}</span></label>')
        panels.append(f'<p id="preview-{key}">{escape(detail)}</p>')
    return f'''<figure class="freight-preview" aria-label="{c['preview']} · {c['sample']}">
      <img src="/assets/freight-at-sea.webp" srcset="/assets/freight-at-sea-small.webp 700w, /assets/freight-at-sea.webp 1280w" sizes="(max-width: 760px) 94vw, 52vw" width="1280" height="853" fetchpriority="high" alt="">
      <figcaption><span>{c['sample']}</span><b>BK-20431</b></figcaption>
      <div class="preview-sheet">
        <div class="preview-meta"><span>{c['preview']}</span><span class="review-status">{c['unsent']}</span></div>
        <h2>{c['subject']}</h2>
        <fieldset><legend class="sr-only">{c['preview_label']}</legend>{''.join(choices)}</fieldset>
        <div class="preview-copy">{''.join(panels)}</div>
      </div></figure>'''


def home_hero(lang):
    c = CONTENT[lang]
    base = '/en/' if lang == 'en' else '/'
    arrow = '<span class="link-arrow" aria-hidden="true">→</span>'
    return f'''<section class="wrap landing landing-hero" aria-labelledby="home-title">
        <div class="hero-message"><p class="section-label">{c['category']}</p>
          <h1 id="home-title">{c['title'][0]} <em>{c['title'][1]}</em></h1>
          <p class="hero-intro"><strong>{c['tagline']}</strong> {c['intro']}</p>
          <div class="landing-actions"><a class="primary-action" href="{base}contact/#contact-email">{c['discuss']} {arrow}</a>
          <a class="quiet-action" href="#hl-home-solutions">{c['see_work']} <span aria-hidden="true">↓</span></a>
          <a class="quiet-action" href="{base}demo/">{c['open_demo']} {arrow}</a></div>
        </div>{preview(c)}
      </section>'''
