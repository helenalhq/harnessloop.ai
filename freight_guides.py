"""Bilingual search entry pages for common freight-forwarding workflows."""
from html import escape

GUIDES = {
    'freight-email-automation': {
        'zh': (
            '货代邮件自动化：怎么把 Outlook 邮件归到正确的票和柜？',
            '适合货代操作与客服团队。从一个授权邮箱开始，用运单号、提单号和箱号识别邮件所属业务，把归不准的邮件留给人核对。',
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
            '货代异常跟进：柜子免堆截止冲突，怎么交接？',
            '台账和新邮件给出不同的免堆截止日期时，先标记冲突并派给负责人，保留两条来源和要查证的问题。',
            (
                ('先核对是不是在说同一件事', '同一个柜有可能同时涉及码头提柜和空柜归还。先看箱号、码头、是哪一类截止、日期和当地时间，不能把提柜截止误当成还柜截止。'),
                ('让双来源留在同一条待办里', '例如，合成样本里台账写周五，改期邮件写周四。先并列，不自动覆盖工作台账。负责人按自己的作业规范向对应码头或承运方确认。'),
                ('把下一步明确交给人', '跟进清单要写谁确认、在哪里查、什么时间前回复、什么情况要升级。看不到数据就写覆盖不足，不把看不到误报为“没有待办”。'),
                ('把这条规则纳入验收', '回放一次改期、一次串柜和一次来源缺失。要求冲突和缺口都能看到，人员能打开原依据，而不是只看见报表上的新日期。'),
            ),
            ('OOCL：免用期和滞箱费用规则示例（仅适用该页面范围）', 'https://www.oocl.com/japan/eng/localinformation/ddfreetime/Pages/default.aspx'),
        ),
        'en': (
            'Shipment exception management: what to do when last free dates conflict',
            'If a shipment record and a change email disagree on a container deadline, record both, assign an owner, and verify before relying on either date.',
            (
                ('Check that the two dates describe the same milestone', 'Confirm the container, terminal, deadline type and local time. The last day to pick up a full container and the deadline to return an empty one are different events and can have different sources.'),
                ('Keep both sources on the same exception', 'In a synthetic example, the shipment record says Friday and a change email says Thursday. Show both without overwriting the source record, then have your operations lead check with the relevant terminal or carrier.'),
                ('Make the handoff actionable', 'Name the person responsible, where to verify, when they need to respond, and when to escalate. A missing feed means unknown coverage, not that there is nothing to do.'),
                ('Replay failures before relying on the brief', 'Include a reschedule, a change concerning the wrong container and one missing source. Verify that the brief preserves conflicting evidence, flags gaps, and lets the operator find the source.'),
            ),
            ('OOCL: example carrier rules for free time and charges (page-specific)', 'https://www.oocl.com/japan/eng/localinformation/ddfreetime/Pages/default.aspx'),
        ),
    },
}

def add_guides(pages, lang):
    en = lang == 'en'
    prefix = '/en/' if en else '/'
    product = prefix + 'freight-assistant/'
    for slug, content in GUIDES.items():
        title, direct, steps, source = content[lang]
        reference, href = source
        panels = ''.join(
            f'<section class="box hl-faq-item"><h2>{escape(h)}</h2><p>{escape(p)}</p></section>'
            for h, p in steps)
        next_label = 'See the AI assistant for freight forwarders' if en else '查看哈洛智能货代智能助手'
        offer_label = 'See what the US$2,500 package includes' if en else '查看 US$2,500 标准版包含什么'
        scope = ('Our current standard package uses these checks in one import operations workflow. Other workflows are assessed separately.' if en else '标准版把这些检查用在一条进口操作流程里。出口、报价或其他流程另行评估。')
        pages[slug] = (title, f'''
          <article>
            <div class="wrap subhero">
              <p class="eyebrow">{'FREIGHT OPERATIONS GUIDE' if en else '货代操作指南'}</p>
              <h1>{escape(title)}</h1>
              <p class="lead">{escape(direct)}</p>
            </div>
            <div class="wrap" style="padding-top: 0">
              {panels}
              <p class="hl-faq-more">{'Reference' if en else '延伸参考'}: <a href="{escape(href)}">{escape(reference)}</a></p>
              <div class="box">
                <h2>{'See it in a working example' if en else '看一条流程怎么跑'}</h2>
                <p>{escape(scope)}</p>
                <p class="hl-approach-links"><a href="{product}">{next_label}</a>
                  <a href="{product}#freight-plan">{offer_label}</a></p>
              </div>
            </div>
          </article>''')
