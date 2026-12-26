"""Bilingual search entry pages for common freight-forwarding workflows."""
from html import escape
from freight_page import STANDARD_PRICE
from freight_practice import exercise, comparison

GUIDE_DATE = "2026-12-22"

GUIDES = {
    'freight-email-automation': {
        'zh': (
            '货代邮件怎么自动归票？',
            '先用 Outlook 邮件中的订舱号或提单号找到货票，再按柜号核对变更范围。只有客户名称、没有可靠编号时，先请对方补充信息。',
            (
                ('先定匹配依据，再让 AI 读邮件', '用台账中已登记的票号、提单号和箱号匹配来信。正文与主题都没有可靠编号，只有客户名或航线时，先放入待确认，不新建或猜测一票。'),
                ('一票多柜，哪一柜需要改？', '邮件明确只改一个柜时，保留其他柜的记录。如果转发链的标题和正文指向不同的柜，先把两处原文交给操作员核实。'),
                ('保留能复核的邮件证据', '保留原邮件日期、发件人、来源和匹配理由。转发时间可能晚于生效时间。用同一批邮件再跑一次，确认没有重复生成待办。'),
                ('怎样验收归票结果？', '先用三封样例建立人工答案，再让助手处理经授权、已脱敏的历史邮件。逐条比对漏配、串柜和误改日期的情况，记下需要人工介入的原因。'),
            ),
            ('Maersk 用提单号或柜号追踪货物', 'https://www.maersk.com/support/faqs/how-to-track-shipments'),
        ),
        'en': (
            'Freight forwarding email automation',
            'Match Outlook emails to shipments by booking or bill of lading number. Check the container ID before applying a change. If a reference is missing, ask the sender.',
            (
                ('Define the matches before automating the inbox', 'Use verified shipment, bill of lading and container identifiers already present in your records. A customer name or a lane alone is not enough to attach a message or create a shipment.'),
                ('Keep shipment-level and container-level changes separate', 'If a bill of lading covers three containers and an email names only one, treat that change as a candidate for that container. If a forward mentions conflicting IDs, leave it unresolved for a person to check.'),
                ('Make every proposed change traceable', 'Keep the source thread, sender, timestamp and match reason visible to the operator. A forwarded copy can contain an older notice. Do not treat the forwarding time as the effective date, or count the same message twice.'),
                ('Test with three emails before connecting live', 'Use the examples above as an answer key. Then compare a run on authorized, de-identified emails with your team’s manual list. Record missed matches, wrong containers and dates changed without evidence.'),
            ),
            ('Maersk shipment tracking by bill of lading or container number', 'https://www.maersk.com/support/faqs/how-to-track-shipments'),
        ),
    },
    'shipment-exception-management': {
        'zh': (
            '码头延长免堆期，就能派车吗？',
            '不能仅凭延期通知派车。逐柜核对免堆截止日、船司放行和提柜预约，再由操作负责人决定。',
            (
                ('先核对免堆截止日 Last Free Day (LFD)', '同一个柜有可能同时涉及码头提柜和空柜归还。先看箱号、码头、是哪一类截止、日期和当地时间，不能把提柜截止误当成还柜截止。'),
                ('怎么确认哪一柜受影响？', '先查通知原文里的柜号。例子中，BL-031 对应两个柜，通知只写明 BOX-A。把通知和原台账放在一起，给 BOX-A 增加一条待复核记录，BOX-B 仍按原截止日跟进。'),
                ('区分估算、延期和放行', '以洛杉矶 TraPac 为例，码头推荐延长免堆期后，仍由船司更新适用 LFD 并解除相关滞期扣留。Terminal49 的估算日期不是船司给出的截止，也不代表货物已可提。各港、码头和船司安排不同，请核对本票来源。'),
                ('把下一步明确交给人', '跟进清单要写谁确认、在哪里查、什么时间前回复、什么情况要升级。看不到数据就写覆盖不足，不把看不到误报为“没有待办”。'),
                ('把这条规则纳入验收', '回放一次改期、一次串柜和一次来源缺失。要求冲突和缺口都能看到，人员能打开原依据，而不是只看见报表上的新日期。'),
            ),
            (('TraPac 洛杉矶：提柜预约与延期处理规则', 'https://losangeles.trapac.com/appointment-policy/'),
             ('Terminal49：如何区分估算与船司公布的 LFD', 'https://help.terminal49.com/articles/8676150765-estimated-last-free-day')),
        ),
        'en': (
            'Last Free Day extended. Can I dispatch?',
            'A terminal extension alone does not confirm release. Check the Last Free Day (LFD), carrier holds and pickup appointment for each container before deciding whether to dispatch.',
            (
                ('Check that the two dates describe the same milestone', 'Confirm the container, terminal, deadline type and local time. The last day to pick up a full container and the deadline to return an empty one are different events and can have different sources.'),
                ('Which container does the extension cover?', 'Read the container ID on the original notice. BL-031 covers two containers, but the notice names only BOX-A. Save the new date beside its original record. Keep BOX-B on the original schedule until its own status changes.'),
                ('Distinguish an estimate, an extension and a release', 'At TraPac Los Angeles, an approved recommendation to extend the LFD still goes to the ocean carrier for a date update and clearance of the relevant demurrage hold. Terminal49’s estimated date is not a carrier commitment or a pickup release. Check the instructions for the actual ocean carrier and terminal.'),
                ('Make the handoff actionable', 'Name the person responsible, where to verify, when they need to respond, and when to escalate. A missing feed means unknown coverage, not that there is nothing to do.'),
                ('Replay failures before relying on the brief', 'Include a reschedule, a change concerning the wrong container and one missing source. Verify that the brief preserves conflicting evidence, flags gaps, and lets the operator find the source.'),
            ),
            (('TraPac Los Angeles: appointment and extension policy', 'https://losangeles.trapac.com/appointment-policy/'),
             ('Terminal49: estimated vs. published Last Free Day', 'https://help.terminal49.com/articles/8676150765-estimated-last-free-day')),
        ),
    },
}

TOPICS = {
    'freight-email-automation': ('matching', 'containers', 'evidence', 'testing'),
    'shipment-exception-management': ('deadlines', 'dispatch', 'release', 'handoff', 'testing'),
}


def guide_sources(slug, lang):
    source = GUIDES[slug][lang][3]
    return (source,) if isinstance(source[0], str) else source


def breadcrumb(slug, lang):
    en = lang == 'en'
    prefix = '/en/' if en else '/'
    return (
        ('Home' if en else '首页', '/en/' if en else '/zh/'),
        ('Freight assistant' if en else '货代智能助手', prefix + 'freight-assistant/'),
        (('Email matching' if en else '邮件归票') if slug == 'freight-email-automation'
         else ('Shipment exceptions' if en else '异常跟进'), prefix + slug + '/'),
    )


def add_guides(pages, lang):
    en = lang == 'en'
    prefix = '/en/' if en else '/'
    product = prefix + 'freight-assistant/'
    for slug, content in GUIDES.items():
        title, direct, steps, _ = content[lang]
        crumbs = breadcrumb(slug, lang)
        trail = ''.join(f'<a href="{path}">{escape(label)}</a><span aria-hidden="true">/</span>' for label, path in crumbs[:-1])
        sources = guide_sources(slug, lang)
        references = ''.join(
            f'<p class="guide-reference"><a href="{escape(href)}">{escape(label)}</a></p>'
            for label, href in sources
        )
        other_slug = next(other for other in GUIDES if other != slug)
        matching = slug == 'freight-email-automation'
        other_title = (('Check release after a storage extension' if en else '核对延期后的放行状态') if matching else
                       ('Practice matching three emails' if en else '试着给三封邮件归票'))
        sample = '/assets/sample-brief.pdf' if en else '/assets/sample-brief-zh.pdf'
        def evidence(topic):
            if topic == 'matching':
                link = f'<a href="{sources[0][1]}">Maersk</a>'
                note = (f'{link} accepts a bill of lading or container number for tracking. The email matching rules here are our proposed checks.'
                        if en else f'{link} 支持用提单号或柜号追踪货物。这里的邮件归票流程是我们建议的核对方法。')
            elif topic == 'release':
                links = [f'<a href="{url}">{label}</a>' for label, url in sources]
                note = ' · '.join(links)
            else:
                return ''
            return f'<p>{note}</p>'

        sections = ''.join(
            f'<section class="guide-section" id="guide-{topic}"><h2><a href="#guide-{topic}">{escape(h)}</a></h2><p>{escape(p)}</p>{evidence(topic)}</section>'
            for topic, (h, p) in zip(TOPICS[slug], steps))
        next_label = 'Explore the freight assistant' if en else '了解货代助手'
        offer_label = f'View the {STANDARD_PRICE} package' if en else f'查看 {STANDARD_PRICE} 标准版交付范围'
        scope = ('Our current standard package uses these checks in one import operations workflow. Other workflows are assessed separately.' if en else '标准版把这些检查用在一条进口操作流程里。出口、报价或其他流程另行评估。')
        pages[slug] = (title, f'''
          <article class="operations">
            <div class="wrap subhero">
              <nav class="guide-crumbs" aria-label="{'Breadcrumb' if en else '面包屑导航'}">{trail}<span aria-current="page">{escape(crumbs[-1][0])}</span></nav>
              <p class="eyebrow">{'FREIGHT OPERATIONS GUIDE' if en else '货代操作指南'}</p>
              <h1>{escape(title)}</h1>
              <p class="lead">{escape(direct)}</p>
              <p class="guide-credit">HarnessLoop <span aria-hidden="true">·</span> <time datetime="{GUIDE_DATE}">{'22 Dec 2026' if en else '2026.12.22'}</time></p>
              <div class="guide-jumps">
                <a href="{prefix}freight-morning-brief/">{'Build a morning brief' if en else '生成异常晨报'} →</a>
                <a href="{prefix}freight-email-triage/">{'Free email triage tool' if en else '免费邮件分类与归票'} →</a>
                <a href="{prefix}last-free-day-checker/">{'Free LFD checker' if en else '免费核对免堆日与放行'} →</a>
                <a href="{'#practice' if matching else '#dispatch-check'}">{('Try the exercise' if en else '开始练习') if matching else ('Compare containers' if en else '对照两柜')} ↓</a>
                <a href="#morning-brief">{'CSV template' if en else '晨报模板'} ↓</a>
                <a href="#guide-sources">{'View sources' if en else '参考资料'} ↓</a>
              </div>
            </div>
            <div class="wrap">{exercise(lang) if matching else comparison(lang)}</div>
            <div class="wrap guide-layout">
              <div>{sections}
                <section class="guide-section" id="guide-sources"><h2>{'Sources' if en else '参考资料'}</h2>{references}</section>
              </div>
              <aside class="guide-related">
                <h2>{'The import morning brief' if en else '进口晨报中的应用'}</h2>
                <p>{escape(scope)}</p>
                <a href="{product}">{next_label}</a>
                <a href="{sample}">{'Read a sample brief (PDF)' if en else '阅读晨报样例（PDF）'}</a>
                <p><a href="{product}#freight-preview">{'See the synthetic two-container example' if en else '查看双柜合成例子'}</a></p>
                <a href="{prefix}demo/">{'Review a draft shipment reply' if en else '试着复核一封货代回信'}</a>
                <a href="{product}#freight-plan">{offer_label}</a>
                <a href="{prefix}{other_slug}/">{escape(other_title)}</a>
                <a href="{prefix}contact/#freight-assessment">{'Request a free setup assessment' if en else '申请免费安装评估'} →</a>
              </aside>
            </div>
          </article>''')


def guide_links(lang):
    en = lang == 'en'
    prefix = '/en/' if en else '/'
    title = 'Freight operations guides' if en else '货代操作指南'
    links = ''.join(
        f'<li><a class="textlink" href="{prefix}{slug}/">{escape(content[lang][0])}</a></li>'
        for slug, content in GUIDES.items()
    )
    return f'<section class="wrap guide-section" aria-labelledby="field-freight-guides"><h2 id="field-freight-guides">{title}</h2><ul>{links}</ul></section>'
