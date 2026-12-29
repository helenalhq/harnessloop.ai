"""Visible bilingual answers and structured data drawn from the same content."""
import json
from html import escape

from lfd_checker import SLUG as LFD
from morning_brief import SLUG as BRIEF
from freight_triage import SLUG as TRIAGE
from freight_guides import GUIDE_DATE, GUIDES, breadcrumb, guide_sources
from freight_page import PAGES, STANDARD_PRICE, STANDARD_USD
from services import SERVICE_SLUGS

ORIGIN = 'https://harnessloop.ai'

# Each topic has the same anchor in both languages. Links sit outside the answer.
TOPICS = {
    'service': (
        ('HarnessLoop 能帮团队做什么？', 'HarnessLoop 为企业定制 AI 助手，接入你授权的系统，核对资料、标出异常并起草回复。比如货代团队可以每天收到一份按柜列出的待办晨报。关键操作仍由人批准。'),
        ('What does HarnessLoop build?', 'HarnessLoop builds custom AI assistants that check records, flag exceptions and draft replies in the systems you approve. A freight team, for example, can start each day with a list of exceptions by container. People approve key actions.'),
        ('solutions/', '查看业务示例', 'Explore workflow examples'),
    ),
    'pricing': (
        ('怎么收费？', f'进口晨报标准版一次性收费 {STANDARD_PRICE}，包括一处办公室、一台电脑、一个进口晨报流程的安装、培训和五个当地工作日的并行核对。安装评估免费。第三方账号和订阅费用另计，其他流程单独报价。'),
        ('How much does it cost?', f'The standard import morning brief costs {STANDARD_PRICE} once for one office, one workstation and one import workflow. Setup includes training and five local business days of parallel checks. Assessment is free. Third-party subscriptions are separate. Other workflows are quoted individually.'),
        ('freight-assistant/#freight-plan', '查看标准版交付范围', 'See what the package includes'),
    ),
    'deployment': (
        ('助手装在哪里？哪些数据会传到外部？', '助手安装在你选定的电脑或工作站，运行记录保存在指定环境。使用云模型或外部渠道前，双方先约定哪些信息可以传出。远程支持需要你的临时授权，并保留操作记录。'),
        ('Where does it run and what data leaves my computer?', 'The assistant runs on a workstation you choose. Run records stay in the agreed environment. Before connecting any cloud model or external service, we agree on what data it may receive. Remote support requires your temporary permission and is logged.'),
        ('solutions/#hl-local-run', '了解本地部署', 'Explore local setup'),
    ),
    'approval': (
        ('AI 会自己发邮件或改单吗？', '对外操作默认停在草稿阶段，待你审批。缺失或不确定的信息会标出待核对。进口晨报标准版本身不含对外自动发信、放货或改单。'),
        ('Will the assistant email customers or edit records on its own?', 'External actions start as drafts for your approval. Uncertain details are flagged for review. The standard import brief excludes outbound customer messaging, cargo release and changes to shipment records.'),
        ('demo/#hl-demo-act-2', '试着复核一封草稿', 'Try reviewing a draft'),
    ),
    'model': (
        ('用哪个模型？账号由谁提供？', '我们根据任务和桌面软件的兼容性选择模型。你使用自己的模型账号，可以查看用量和费用。'),
        ('Which model do you use and who provides the account?', 'We select a model that fits the task and your desktop software. You use your own model account, so you can track usage and cost.'),
        None,
    ),
    'filing': (
        ('你们会代办 ISF 或报关申报吗？', '不代办。助手可以核对资料、准备草稿并提醒期限。具体申报方式请与你的报关专业人员确认。'),
        ('Do you file ISF or customs entries for us?', 'No. The assistant can check information, prepare drafts and flag deadlines. Confirm filing arrangements with your customs specialist.'),
        None,
    ),
    'equipment': (
        ('需要什么设备？', '通常一台办公电脑或工作站即可。我们会在安装评估时确认具体配置、系统和权限要求。'),
        ('What hardware do we need?', 'An office computer or workstation is usually enough. We confirm device requirements, software and permissions during the assessment.'),
        None,
    ),
    'support': (
        ('出错了怎么办？', '每次运行都留下日志和复核记录，方便追查来源。我们优先修复问题，并在合作时约定支持方式和响应时间。'),
        ('What if something goes wrong?', 'Logs and review records help trace what happened. We prioritize fixes and agree on support and response times with you before setup.'),
        ('how-it-works/', '了解如何验证和改进', 'See how we test changes'),
    ),
    'software': (
        ('和 SaaS 工具有什么不同？', '你可以选择运行环境。我们按你的作业规范配置助手，事先约定系统连接、数据权限和人工复核步骤。我们提供年度维保，不按席位收费。'),
        ('How does it differ from a SaaS subscription?', 'You choose the environment. We configure a workflow around your procedures, agree on integrations, access and human review, and offer annual maintenance without per-seat fees.'),
        None,
    ),
    'timeline': (
        ('多长时间能上线？', '约定样本验证通过后，部署通常在两周内完成，不含与原流程并行核对的时间。具体安排以任务评估为准。'),
        ('How long does setup take?', 'Once we verify the agreed examples, installation typically takes about two weeks, excluding parallel testing with your existing process. Timing depends on the assessment.'),
        ('freight-assistant/#freight-pilot', '查看进口晨报验收步骤', 'See how we verify the import brief'),
    ),
    'contact': (
        ('我会和谁合作？', 'HarnessLoop 由一人运营，你直接与负责人合作。初次联系只需描述具体任务，无需发送客户资料、账号或真实单据。'),
        ('Who will I work with?', 'HarnessLoop is a one-person business. You work directly with the owner. Start with a description of one task and leave out customer data, credentials and live documents.'),
        ('contact/#contact-email', '联系 HarnessLoop', 'Contact HarnessLoop'),
    ),
}

FAQ = {lang: [topic[i] for topic in TOPICS.values()] for i, lang in enumerate(('zh', 'en'))}


def extend(pages, lang):
    en = lang == 'en'
    base = '/en/' if en else '/'
    title = 'Frequently asked questions' if en else '常见问题'
    label = 'Working with HarnessLoop' if en else '合作指南'
    lead = ('Find out what the assistant does, how much setup costs and who controls your data.'
            if en else '了解助手能做什么、如何收费，以及谁能访问你的数据。')
    jump = ''.join(
        f'<a href="#faq-{key}">{labels[en]}</a>'
        for key, labels in (
            ('pricing', ('报价', 'Pricing')), ('deployment', ('数据与部署', 'Data and setup')),
            ('approval', ('审批', 'Approvals')), ('timeline', ('交付时间', 'Timeline'))
        )
    )
    answers = []
    for key, (zh_answer, en_answer, link) in TOPICS.items():
        question, answer = en_answer if en else zh_answer
        opened = ' open' if key == 'service' else ''
        more = (f'<a class="answer-link" href="{base}{link[0]}">{link[1 + en]} <span aria-hidden="true">→</span></a>'
                if link else '')
        answers.append(f'<details class="faq-question" id="faq-{key}"{opened}>'
                       f'<summary>{escape(question)}</summary><p>{escape(answer)}</p>{more}</details>')
    pages['faq'] = (title, f'''<div class="wrap subhero">
      <span class="eyebrow">{label}</span><h1>{title}</h1><p class="lead">{lead}</p>
      <nav class="answer-nav" aria-label="{'Jump to a topic' if en else '按主题查看'}">{jump}</nav>
    </div><section class="wrap hl-faq-list">{''.join(answers)}</section>''')


def structured(lang, slug, title, desc, image):
    en = lang == 'en'
    path = ('/en/' if en else '/') + slug + '/' if slug else f'/{lang}/'
    url = ORIGIN + path
    org = {'@type': 'Organization', '@id': ORIGIN + '/#organization',
           'name': 'HarnessLoop', 'url': ORIGIN, 'email': 'contact@harnessloop.ai'}
    if not en:
        org['alternateName'] = '哈洛智能'
    provider = {'@id': org['@id']}
    web = {'@type': 'WebSite', '@id': ORIGIN + '/#website', 'url': ORIGIN, 'name': 'HarnessLoop',
           'publisher': provider, 'inLanguage': ['zh-CN', 'en']}
    page = {
        '@type': 'FAQPage' if slug == 'faq' else 'WebPage',
        '@id': url + '#webpage', 'url': url, 'name': title + ' | HarnessLoop',
        'description': desc, 'inLanguage': 'en' if en else 'zh-CN',
        'isPartOf': {'@id': web['@id']}, 'about': provider, 'image': image,
    }
    if slug in ('', 'freight-assistant', *SERVICE_SLUGS):
        service = {'@type': 'Service', '@id': url + '#service', 'url': url,
                   'name': PAGES[lang]['title'] if slug == 'freight-assistant' else title,
                   'description': desc, 'provider': provider}
        if slug == 'freight-assistant':
            service['offers'] = {'@type': 'Offer', 'price': STANDARD_USD, 'priceCurrency': 'USD',
                                 'url': url + '#freight-plan',
                                 'name': 'Import Morning Brief Standard' if en else '进口晨报标准版'}
        page['mainEntity'] = service
    elif slug in GUIDES:
        headline, direct = GUIDES[slug][lang][:2]
        page['mainEntity'] = {
            '@type': 'Article', '@id': url + '#article', 'headline': headline, 'description': direct,
            'dateModified': GUIDE_DATE, 'mainEntityOfPage': {'@id': page['@id']}, 'inLanguage': page['inLanguage'],
            'author': provider, 'publisher': provider, 'image': image,
            'citation': [href for _, href in guide_sources(slug, lang)],
        }
        page['breadcrumb'] = {
            '@type': 'BreadcrumbList',
            'itemListElement': [{'@type': 'ListItem', 'position': i, 'item': ORIGIN + href, 'name': label}
                                for i, (label, href) in enumerate(breadcrumb(slug, lang), start=1)],
        }
    elif slug in (LFD, TRIAGE, BRIEF):
        page['mainEntity'] = {
            '@type': 'WebApplication', 'name': title, 'url': url, 'description': desc,
            'inLanguage': page['inLanguage'], 'applicationCategory': 'BusinessApplication',
            'operatingSystem': 'Any', 'isAccessibleForFree': True, 'publisher': provider,
            'offers': {'@type': 'Offer', 'price': 0, 'priceCurrency': 'USD'},
        }
    elif slug == 'faq':
        page['mainEntity'] = [
            {'@type': 'Question', 'url': url + '#faq-' + key, 'name': q,
             'acceptedAnswer': {'@type': 'Answer', 'text': a}}
            for key, (q, a) in zip(TOPICS, FAQ[lang])
        ]
    graph = {'@context': 'https://schema.org', '@graph': [org, web, page]}
    data = json.dumps(graph, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    return f'<script type="application/ld+json">{data}</script>'
