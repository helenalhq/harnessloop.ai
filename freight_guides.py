"""Bilingual search entry pages for common freight-forwarding workflows."""
from html import escape
from freight_page import STANDARD_PRICE

GUIDES = {
    'freight-email-automation': {
        'zh': (
            '货代邮件自动化：Outlook 邮件怎么归票、归柜？',
            '货代邮件归票可以从一个授权 Outlook 邮箱开始：用运单号、提单号和箱号匹配邮件与台账，归不准的交给操作员核对。',
            (
                ('先定匹配依据，再让 AI 读邮件', '用台账中已登记的票号、提单号和箱号匹配来信。正文与主题都没有可靠编号，只有客户名或航线时，先放入待确认，不新建或猜测一票。'),
                ('同票多柜，变更不能一键覆盖', '一票三柜，改期邮件只提到一个箱号时，只将它列为该柜的候选变更。票级信息和柜级截止分别保留；转发邮件里出现两个不同的箱号时也按歧义处理。'),
                ('保留能复核的邮件证据', '操作员需要看到原邮件日期、发件人、可访问的来源和匹配理由。拿旧邮件和新邮件并排看，不把转发时间误当生效时间；重新导入时也不应把同一封邮件算两次。'),
                ('用这三类邮件试装', '选一封明确对应一个柜的改期邮件、一封同票但涉及多个柜的邮件，再选一封没有可靠编号的来信。验收时应看到：一条清楚归票、一条逐柜分开、一条待人工。'),
            ),
            ('CloudComex：货代邮件与资料处理', 'https://www.cloudcomex.com/zh'),
        ),
        'en': (
            'Freight email automation: match Outlook emails to the right shipment',
            'Start with one authorized inbox. Match messages to existing shipment and container references, and send ambiguous matches for internal review.',
            (
                ('Define the matches before automating the inbox', 'Use verified shipment, bill of lading and container identifiers already present in your records. A customer name or a lane alone is not enough to attach a message or create a shipment.'),
                ('Keep shipment-level and container-level changes separate', 'If a bill of lading covers three containers and an email names only one, treat that change as a candidate for that container. If a forward mentions conflicting IDs, leave it unresolved for a person to check.'),
                ('Make every proposed change traceable', 'Keep the source thread, sender, timestamp and match reason visible to the operator. A forwarded copy can contain an older notice. Do not treat the forwarding time as the effective date, or count the same message twice.'),
                ('Test with three emails before connecting live', 'Choose one clear match, one change across a shipment with several containers, and one message that lacks a reliable reference. The results should show a clean match, separate container follow-ups and an unresolved item.'),
            ),
            ('CloudComex: freight email and document intake', 'https://www.cloudcomex.com/'),
        ),
    },
    'shipment-exception-management': {
        'zh': (
            '海运异常跟进：免堆截止与船司放行怎么核对？',
            '免堆截止（Last Free Day (LFD)）变更不等于船司放行。台账、码头通知和船司状态不一致时，按柜核对并保留每条证据，让负责人查证后再决定是否派车。',
            (
                ('先核对是不是在说同一件事', '同一个柜有可能同时涉及码头提柜和空柜归还。先看箱号、码头、是哪一类截止、日期和当地时间，不能把提柜截止误当成还柜截止。'),
                ('码头延长了免费期，现在能派车吗？', '不能仅凭延期派车。合成案例中，码头只延长 A 柜的堆存免费期，船司仍显示 A 柜未放行，B 柜也没有任何新延期。A 柜保留两条记录，交操作负责人向船司核对适用的截止和放行状态，并核实码头能否提柜及预约。B 柜保留原有截止，不把 A 柜的变更套用过去。'),
                ('区分估算、延期和放行', '以洛杉矶 TraPac 为例，码头推荐延长免堆期后，仍由船司更新适用 LFD 并解除相关滞期扣留。Terminal49 的估算日期不是船司给出的截止，也不代表货物已可提。各港、码头和船司安排不同，请核对本票来源。'),
                ('把下一步明确交给人', '跟进清单要写谁确认、在哪里查、什么时间前回复、什么情况要升级。看不到数据就写覆盖不足，不把看不到误报为“没有待办”。'),
                ('把这条规则纳入验收', '回放一次改期、一次串柜和一次来源缺失。要求冲突和缺口都能看到，人员能打开原依据，而不是只看见报表上的新日期。'),
            ),
            (('TraPac 洛杉矶：提柜预约与延期处理规则', 'https://losangeles.trapac.com/appointment-policy/'),
             ('Terminal49：如何区分估算与船司公布的 LFD', 'https://help.terminal49.com/articles/8676150765-estimated-last-free-day')),
        ),
        'en': (
            'Shipment exception management: check the Last Free Day (LFD) and holds',
            'An extension to terminal free time does not clear a carrier hold. If sources disagree on the last free day, keep both records and assign a human to verify the deadline, release and pickup appointment before dispatch.',
            (
                ('Check that the two dates describe the same milestone', 'Confirm the container, terminal, deadline type and local time. The last day to pick up a full container and the deadline to return an empty one are different events and can have different sources.'),
                ('The terminal extended free time. Can I dispatch the truck?', 'Not on that notice alone. In this synthetic example, terminal storage free time was extended for container A only, but the carrier still shows a hold on A. Keep both records. The import lead verifies the applicable deadline and release with the carrier, then checks pickup availability and the appointment with the terminal. Container B keeps its original deadline; A’s extension does not apply to B.'),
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
        other_title = GUIDES[other_slug][lang][0]
        sections = ''.join(
            f'<section class="guide-section" id="guide-{topic}"><h2><a href="#guide-{topic}">{escape(h)}</a></h2><p>{escape(p)}</p></section>'
            for topic, (h, p) in zip(TOPICS[slug], steps))
        next_label = 'Explore the freight assistant' if en else '了解货代助手'
        offer_label = f'View the {STANDARD_PRICE} package' if en else f'查看 {STANDARD_PRICE} 标准版交付范围'
        scope = ('Our current standard package uses these checks in one import operations workflow. Other workflows are assessed separately.' if en else '标准版把这些检查用在一条进口操作流程里。出口、报价或其他流程另行评估。')
        pages[slug] = (title, f'''
          <article>
            <div class="wrap subhero">
              <nav class="guide-crumbs" aria-label="{'Breadcrumb' if en else '面包屑导航'}">{trail}<span aria-current="page">{escape(crumbs[-1][0])}</span></nav>
              <p class="eyebrow">{'FREIGHT OPERATIONS GUIDE' if en else '货代操作指南'}</p>
              <h1>{escape(title)}</h1>
              <p class="lead">{escape(direct)}</p>
              <p class="guide-credit">HarnessLoop <span aria-hidden="true">·</span> <a href="#guide-sources">{'View sources' if en else '查看参考资料'} ↓</a></p>
            </div>
            <div class="wrap guide-layout">
              <div>{sections}
                <section class="guide-section" id="guide-sources"><h2>{'Sources' if en else '参考资料'}</h2>{references}</section>
              </div>
              <aside class="guide-related">
                <h2>{'The import morning brief' if en else '进口晨报中的应用'}</h2>
                <p>{escape(scope)}</p>
                <a href="{product}">{next_label}</a>
                <p><a href="{product}#freight-preview">{'See the synthetic two-container example' if en else '查看双柜合成例子'}</a></p>
                <a href="{prefix}demo/">{'Review a draft shipment reply' if en else '试着复核一封货代回信'}</a>
                <a href="{product}#freight-plan">{offer_label}</a>
                <p><a href="{prefix}{other_slug}/">{escape(other_title)}</a></p>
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
