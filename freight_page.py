"""Product page for a scoped import-operations deployment; all examples are synthetic."""
from html import escape
from freight_workflow import walkthrough

STANDARD_USD = 2500
STANDARD_PRICE = f'US${STANDARD_USD:,}'

PAGES = {
    'zh': {
        'title': '货代智能助手',
        'hero': '每天一份晨报，看清哪一柜需要跟进。',
        'lead': '助手把业务邮件与货运台账逐柜核对，列出有冲突的日期、原始凭据和下一步负责人。派车和放货由你的团队决定。',
        'cta': '查看标准版与价格',
        'short_price': '标准版 · 一次性',
        'sample': '查看晨报样例（PDF）',
        'walk': '看完整操作演示',
        'example': '晨报预览 · 合成场景',
        'status': '待核对',
        'issue': '码头延长了 A 柜的堆存免费期，可以派车吗？',
        'sources': (('码头通知', '只延长 A 柜的码头堆存免费期，B 柜截止不变'), ('船司状态', 'A 柜仍未放行')),
        'action': '晨报保留两处来源，不推定船司的免堆截止已变更。进口操作负责人先核实船司放行和提柜预约，再决定是否派车。助手不自行放货，也不修改台账。',
        'features_title': '接着用你的货代系统，少在系统之间来回查',
        'features': (
            ('按票、按柜对照','同一张提单有多个柜，也分别列出各自的截止和待办。'),
            ('先看需要人处理的事','并列显示日期冲突、未确认到账或待审批项，并说明接下来该核对什么。'),
            ('报告可回查、可交接','保留来源和报告版本。正式配置后可投递到约定的 Outlook 或 Teams，负责人不用翻回所有邮件。'),
        ),
        'offer_label': '进口晨报标准版',
        'offer_title': '标准版包含哪些服务？',
        'offer_payment': '一次性项目价',
        'offer_intro': '我们为一支进口操作团队安装助手，配置每天的晨报流程，再和人工清单逐项核对。',
        'included': (
            '一处办公室 · 一台工作电脑 · 一个进口晨报流程',
            '在客户电脑安装助手，配置一份标准台账导出、一处授权业务邮箱或邮件导出。',
            '交付晨报模板、待核事项工作台、运行记录与操作手册；培训一位负责人。',
            '与人工清单并行核对五个当地工作日；若客户同意并通过权限和投递测试，可设置一处内部 Outlook 或 Teams 投递。',
            '验收后 14 天内修正在约定范围内发现的问题。',
        ),
        'excluded': '不含对外自动发信、放货、改单、多办公室或新增系统开发。第三方账号与订阅由客户自行准备。',
        'offer_cta': '申请安装评估',
        'offer_caption': '先确认电脑、数据来源和权限，双方确认交付范围后再下单。无需先付款。',
        'pilot_title': '怎么确认装好后能用',

        'pilot_steps': (
            ('先用历史样本','约定数据处理方式后，用脱敏台账和变更邮件回放一个历史工作日；不需要先开正式账号。'),
            ('把结果摊开对照','拿晨报和人工清单核对漏项、串柜、冲突和耗时；看哪些已经能用，哪些仍需团队确认。'),
            ('签认后交接','业务负责人核对关键待办、证据和缺口。定时运行或内部投递在授权和实测通过后启用。'),
        ),
        'footer_cta': '邮件申请安装评估',
        'footnote': '首次联系我们只需描述团队规模、现用系统和目前最容易漏的事项。请不要在邮件里附真实单据、账号或客户资料。',
    },
    'en': {
        'title': 'AI Assistant for Freight Forwarders',
        'hero': 'See which imports need attention this morning.',
        'lead': 'The assistant matches Outlook emails to your shipment records. Your morning brief shows conflicting dates, source messages and the next check for each container. Your team decides when to dispatch.',
        'cta': 'See package & price',
        'short_price': 'Standard package · one-time',
        'sample': 'View a full sample brief (PDF)',
        'walk': 'See the full workflow',
        'example': 'MORNING BRIEF PREVIEW · SYNTHETIC EXAMPLE',
        'status': 'Needs verification',
        'issue': 'The terminal extended storage free time for Container A. Can you dispatch?',
        'sources': (('Terminal notice', 'Terminal storage free time extended for A only; B’s deadline stays the same'), ('Carrier status', 'Container A is still on hold')),
        'action': 'The brief keeps both sources and does not assume the carrier’s last free day changed. The import operations lead confirms carrier release and the pickup appointment before dispatch. The assistant does not release cargo or edit shipment records.',
        'features_title': 'Work from the freight systems you already use',
        'features': (
            ('Match by shipment and container','Keep deadlines and follow-ups separate even when several containers share the same bill of lading.'),
            ('Put exceptions first','Show conflicting dates, unconfirmed payments or pending approvals together with what a person should check next.'),
            ('Trace the report and hand it off','Keep sources and report versions. Once configured, deliver to the agreed Outlook or Teams channel without asking the lead to dig through every thread.'),
        ),
        'offer_label': 'IMPORT MORNING BRIEF · STANDARD',
        'offer_title': 'What’s included in the standard package?',
        'offer_payment': 'one-time package price',
        'offer_intro': 'We install the assistant for one import team, configure the daily brief and compare it with your manual checklist.',
        'included': (
            'One office, one workstation, and one import morning-brief workflow.',
            'Local assistant setup using one standard shipment export and one approved mailbox or mail export.',
            'Brief template, exception workbench and run history, plus a runbook and training for one operations lead.',
            'Five local business days of comparison with your manual checklist. One internal Outlook or Teams destination can be configured after access and delivery checks.',
            '14 days of fixes for in-scope issues after acceptance.',
        ),
        'excluded': 'No outbound customer messaging, cargo release, edits to shipment records, multi-office deployment, or new integrations. Third-party accounts and subscriptions are not included.',
        'offer_cta': 'Request a setup assessment',
        'offer_caption': 'Confirm the workstation, inputs and permissions before ordering. No payment is due to request an assessment.',
        'pilot_title': 'How we verify it with your team',

        'pilot_steps': (
            ('Replay historical samples','After agreeing on data handling, use de-identified shipment records and change emails from one historical business day. No production access needed up front.'),
            ('Compare against the manual list','Check missed items, mismatched containers, conflicting evidence and time spent. See what works and what still needs a human check.'),
            ('Hand over after sign-off','Your lead signs off on critical follow-ups, evidence, and gaps. Scheduling or internal delivery is enabled only after authorization and testing.'),
        ),
        'footer_cta': 'Email us about setup',
        'footnote': 'For your first email, tell us the size of your team, the tools you use and what tends to slip through. Please leave out shipment documents, credentials and customer information.',
    },
}


FREIGHT_FAQ = {
    'zh': (
        ('它是新的货代软件吗？', '不是新的货代管理系统。助手使用你授权的台账导出和业务邮箱处理待办，原系统继续保留正式记录。'),
        ('只做进口吗？', '现有标准版先交付一条进口操作流程。出口跟单、报价、订舱或客服自动回复可以讨论，但不属于现成套餐。'),
        ('能和 Outlook 或 Teams 一起用吗？', '可评估经授权的 Outlook 邮箱或邮件导出；管理员授权并测试通过后，可配置一处 Outlook 或 Teams 内部投递。未接通的系统不会假装已读取。'),
        (f'{STANDARD_PRICE} 包括什么？', '一次性安装交付：一处办公室、一台工作电脑、一条进口晨报工作流，包含操作交接及五个当地工作日并行核对。评估不收费，外部账户和订阅不包含。'),
    ),
    'en': (
        ('Does it replace our freight forwarding software?', 'No. It works from approved shipment exports and business email. Your current freight software remains the system of record.'),
        ('Is it for imports only?', 'The current standard package covers one import operations workflow. Export follow-up, quoting, booking and automated customer replies may be discussed, but are not included.'),
        ('Can we use Outlook or Teams?', 'We assess access to one approved Outlook inbox or a mail export. One internal Outlook or Teams destination can be set up after permission and delivery checks. Unconnected sources are never represented as read.'),
        (f'What does {STANDARD_PRICE} cover?', 'One-time setup for one office, one workstation and one import morning brief, plus handover and five local business days of parallel checks. Assessment is free. Third-party accounts and subscriptions are not included.'),
    ),
}

def _guides(base, lang):
    labels = (('Freight email automation: matching Outlook to shipments',
               'Shipment exception management: conflicting last free days')
              if lang == 'en' else
              ('货代邮件自动化：Outlook 邮件怎么归票',
               '货代异常跟进：免堆截止不一致怎么办'))
    return ''.join(f'<a href="{base}{slug}/">{escape(label)}</a>' for slug, label in
                   zip(('freight-email-automation', 'shipment-exception-management'), labels))


def _cards(items):
    return ''.join(f'<li><h3>{escape(title)}</h3><p>{escape(body)}</p></li>' for title, body in items)


def add_freight(pages, lang):
    c = PAGES[lang]
    base = '/en/' if lang == 'en' else '/'
    contact = f'{base}contact/#freight-assessment'
    brief = '/assets/sample-brief.pdf' if lang == 'en' else '/assets/sample-brief-zh.pdf'
    sources = ''.join(f'<div><dt>{escape(title)}</dt><dd>{escape(body)}</dd></div>'
                      for title, body in c['sources'])
    en = lang == 'en'
    faq_title = 'Questions freight teams ask' if en else '货代团队常问的问题'
    faq = ''.join(f'<details class="hl-freight-faq-item"><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in FREIGHT_FAQ[lang])
    scope = ('The standard package covers imports. Exports and quotes are assessed separately.' if en else '标准版适用于进口操作。出口、询报价等流程另行评估。')
    guides = _guides(base, lang)
    included = ''.join(f'<li>{escape(item)}</li>' for item in c['included'])
    pages['freight-assistant'] = (c['title'], f'''<div class="hl-solutions hl-freight-product">
      <section class="hl-solutions-hero" aria-labelledby="hl-freight-title">
        <div class="wrap hl-hero-grid">
          <div class="hl-hero-copy">
            <p class="hl-kicker">{"HARNESSLOOP · FREIGHT OPERATIONS" if en else "哈洛智能 · 国际货代作业"}</p>
            <h1 id="hl-freight-title">{escape(c['title'])}</h1>
            <p class="hl-freight-value">{escape(c['hero'])}</p>
            <p class="hl-intro">{escape(c['lead'])}</p>
            <p class="hl-freight-scope">{escape(scope)}</p>
            <div class="hl-actions">
              <a class="hl-action hl-action--primary" href="#freight-plan">{escape(c['cta'])}</a>
              <a class="hl-action hl-action--secondary" href="{brief}">{escape(c['sample'])}</a>
            </div>
            <p class="hl-freight-short-price"><strong>{STANDARD_PRICE}</strong> <span>{escape(c['short_price'])}</span></p>
          </div>
          <section class="hl-sample hl-freight-proof" id="freight-preview" aria-labelledby="freight-exception">
            <p class="hl-kicker">{escape(c['example'])}</p>
            <p class="hl-freight-badge">{escape(c['status'])}</p>
            <h2 id="freight-exception">{escape(c['issue'])}</h2>
            <dl>{sources}</dl>
            <p class="hl-freight-next">{escape(c['action'])}</p>
            <div class="hl-actions"><a class="hl-action hl-action--primary" href="{contact}">{escape(c['offer_cta'])}</a></div>
            <a class="hl-biz-text" href="#hl-freight-workflow">{escape(c['walk'])} <span aria-hidden="true">↓</span></a>
            <p><a class="hl-biz-text" href="{base}last-free-day-checker/">{'Try the free LFD &amp; release checker' if en else '免费核对免堆截止日与放行状态'} →</a></p>
            <p><a class="hl-biz-text" href="{base}shipment-exception-management/">{'How to check holds and last free days' if en else '免堆截止和船司放行怎么核对'} <span aria-hidden="true">→</span></a></p>
          </section>
        </div>
      </section>
      <section class="wrap hl-showcases" aria-labelledby="freight-features-title">
        <h2 id="freight-features-title">{escape(c['features_title'])}</h2>
        <ol class="hl-run-steps hl-freight-page-cards">{_cards(c['features'])}</ol>
        <p><a class="hl-biz-text" href="{base}freight-morning-brief/">{'Build a free morning brief from your emails and ledger' if en else '用自己的邮件和台账免费生成异常晨报'} →</a></p>
        <p><a class="hl-biz-text" href="{base}freight-email-triage/">{'Classify and match your freight emails for free' if en else '免费分类邮件并核对货票'} →</a></p>
        <p><a class="hl-biz-text" href="{base}freight-email-automation/#practice">{'Try matching three Outlook emails to shipments' if en else '动手试试三封 Outlook 邮件如何归票、归柜'} <span aria-hidden="true">→</span></a></p>
        {walkthrough(lang)}
      </section>
      <section class="wrap hl-showcases hl-freight-offer-wrap" id="freight-plan" aria-labelledby="freight-offer-title">
        <div class="hl-freight-offer">
          <div>
            <p class="hl-kicker">{escape(c['offer_label'])}</p>
            <h2 id="freight-offer-title">{escape(c['offer_title'])}</h2>
            <p class="hl-freight-amount"><strong>{STANDARD_PRICE}</strong><span>{escape(c['offer_payment'])}</span></p>
            <p>{escape(c['offer_intro'])}</p>
            <div class="hl-actions"><a class="hl-action hl-action--primary" href="{contact}">{escape(c['offer_cta'])}</a></div>
            <p class="hl-freight-advice">{escape(c['offer_caption'])}</p>
          </div>
          <div>
            <ul class="hl-freight-included">{included}</ul>
            <p class="hl-freight-advice">{escape(c['excluded'])}</p>
          </div>
        </div>
      </section>
      <section class="wrap hl-showcases hl-freight-pilot" id="freight-pilot" aria-labelledby="freight-pilot-title">
        <h2 id="freight-pilot-title">{escape(c['pilot_title'])}</h2>
        <ol class="hl-run-steps hl-freight-page-cards">{_cards(c['pilot_steps'])}</ol>
        <div class="hl-actions"><a class="hl-action hl-action--primary" href="{contact}">{escape(c['footer_cta'])}</a></div>
        <p class="hl-freight-advice">{escape(c['footnote'])}</p>
      </section>
      <section class="wrap hl-showcases hl-freight-faq" aria-labelledby="freight-faq-title">
        <h2 id="freight-faq-title">{faq_title}</h2>
        {faq}
        <div class="hl-approach-links" aria-label="{'Freight operations guides' if en else '货代操作指南'}">{guides}</div>
        <p><a class="hl-biz-text" href="{base}solutions/">{'How we set up other workflows' if en else '其他业务流程如何部署'} <span aria-hidden="true">→</span></a></p>
      </section>
    </div>''')
