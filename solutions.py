"""Bilingual Solutions page, built with the existing site components."""
from html import escape
from freight_workflow import walkthrough
from intake import ENABLED


COPY = {
    'zh': {
        'title': '如何设计与部署企业 AI 助手',
        'eyebrow': '从业务任务出发',
        'promise': '你描述业务，我们接通获准的系统，交付能运行、能持续改进的助手。',
        'jump': '看两个示例',
        'showcases': '看两个业务示例，从输出到人工复核。',
        'details': '查看助手如何处理',
        'evidence': '查看货代示例背后的官方规则',
        'anchors': ('货代智能助手', '医学文献简报'),
        'industries': ('货运代理', '医学研究与情报'),
        'alts': ('集装箱与起重机组成的港口作业场景', '桌面上的研究资料与阅读笔记'),
        'diagram': ('本地工作流', '看架构图', (
            ('授权资料', '你允许访问的信息和工具'),
            ('你的助手', '在你配置的电脑或工作站运行'),
            ('待复核结果', '简报或草稿，并附来源依据'),
        )),
        'run_kicker': '从设计到交付',
        'delivery': '你会拿到什么',
        'final': '从你每天要做的一件事开始。',
        'intro': '先选一个值得自动化的业务流程，接入授权系统，再约定输出、人工复核和验收标准。下面用货代和医学文献两个合成示例，说明同一方法如何用于不同任务。',
        'run_title': '在本地怎么运行',
        'run_steps': (
            ('先明确任务', '带来一份不含敏感信息的流程样例。一起确定输入、可用资料、访问权限和哪些结果必须由人复核。'),
            ('在本地安装与运行', '在支持的电脑或工作站安装运行组件，配置流程与工具。只用授权来源，可手动运行；设备和环境支持时，也可按约定定时运行。'),
            ('交付结果，保留依据', '在约定的本地界面或获准渠道查看简报或草稿，以及运行记录和来源依据。不确定或失败的项目交由人工处理，对外发送按约定执行。'),
        ),
        'scope': '交付包括配置好的本地流程、约定的系统连接、输出模板，以及运行和复核记录。用约定样例验收；后续纠错进入独立验证，通过且经你批准后再更新。',
        'cta': '提交类似需求' if ENABLED else '讨论你的工作流程',
        'cards': (
            ('货代智能助手', '把分散在货运系统、邮件里的进口动态变成一份晨报：哪票有变化、哪一柜临近免堆截止、哪项还要核对。客服在 Outlook 或 Teams 收到重点，负责人再到工作台追溯和接手。',
             ('按票、按柜归集获准读取的记录与改期邮件。需要核对码头口径时，由负责人补充依据。',
              '来源冲突、材料缺失或投递结果不明时，标记待核，不把未知当作已确认。',
              '定时生成有版本的晨报，按约定渠道投递。未经授权不改原系统、不放货、不代申报。',
              '负责人能查看待办、证据和投递记录；更正保留原记录和新版本。'),
             '晨报中的一条异常（合成）',
             (('免堆截止日期冲突', '货运台账和改期邮件显示的最后免堆日不同。'),
              ('晨报待办', '保留两条来源，列入待核，不承诺未确认日期。'),
              ('处理状态', '由负责人核对码头口径，确认后再更新。'))),
            ('医学文献及情报管理助手', '不只知道有新文献，还能看清新增证据可能改变什么、每条结论能追到哪里。研究人员保留最终判断。',
             ('按主题跟踪获准查阅的文献、指南和研究登记来源。',
              '对照已有简报，标出哪些结论可能需要更新、哪些暂不变、哪些仍不确定；保留来源链接、发布日期和原文位置。',
              '由研究人员核对原文与证据强度，再决定是否更新简报。用于研究与情报，不提供临床建议。'),
             '示例证据提示（合成）',
             (('新线索', '跟踪主题下出现一项新的公开研究，目前只读到摘要。'),
              ('证据边界', '不能据此判断建议是否改变。'),
              ('下一步', '核对全文和研究方法后，再决定是否更新简报。'))),
        ),
        'src_label': '出处',
        'isf': {
            'title': 'ISF 申报倒计时（合成示例）',
            'rows': (('船名', 'VESSEL ZZ'), ('预计装船', '11 月 26 日'), ('申报截止', '装船前 24 小时'), ('状态', '待补文件 · 未申报')),
            'note': '合成示例：非实时运行。ISF 须经 ABI/ACE 电子申报（美国海关与边境保护局要求）；我们做草拟、核对与期限看护，不代做申报。',
            'src': '19 CFR § 113.62',
        },
    },
    'en': {
        'title': 'How we build and deploy custom AI assistants',
        'eyebrow': 'START WITH THE WORK',
        'promise': 'Show us the work. We connect approved systems and deliver an assistant that runs and improves with feedback.',
        'jump': 'Explore the examples',
        'showcases': 'Two examples, from output to human review.',
        'details': 'How the assistant handles it',
        'evidence': 'Official rules behind the freight example',
        'anchors': ('Freight Forwarding Assistant', 'Medical literature brief'),
        'industries': ('FREIGHT FORWARDING', 'MEDICAL RESEARCH & INTELLIGENCE'),
        'alts': ('Container terminal with cranes and cargo containers', 'Research papers and reading notes laid out on a desk'),
        'diagram': ('Local workflow', 'View architecture', (
            ('Authorized sources', 'Information and tools you approve'),
            ('Your assistant', 'Runs on your configured computer or workstation'),
            ('Output for review', 'A brief or draft with source evidence'),
        )),
        'run_kicker': 'FROM DESIGN TO DELIVERY',
        'delivery': 'What you receive',
        'final': 'Start with one task your team does every day.',
        'intro': 'Start with one workflow worth automating. Agree which systems we can connect, what people need to review, and what counts as a pass. The freight and medical literature examples below show how the same approach works for different tasks.',
        'run_title': 'How it runs',
        'run_steps': (
            ('Agree on the task', 'Bring a workflow example without sensitive details. We agree on the inputs, sources, access and what needs human review.'),
            ('Install and run locally', 'Install the runner on a supported computer or workstation, then configure the workflow and tools. Run it manually or on an agreed schedule where supported, using only authorized sources.'),
            ('Review the output and its evidence', 'See the brief or draft, run log and source evidence in the agreed local interface or approved channel. Uncertain or failed items go to a person. External sends follow the agreed rules.'),
        ),
        'scope': 'You receive a configured local workflow, agreed integrations, output templates, and run and review records. We verify it on agreed examples. Later corrections become candidate changes, tested separately and released only with your approval.',
        'cta': 'Discuss a similar request' if ENABLED else 'Discuss your workflow',
        'cards': (
            ('Freight Forwarding Assistant', 'Turn scattered shipment records and emails into one import brief: what changed, which container is nearing its last free day and what still needs checking. Agents receive the brief in Outlook or Teams; the operations lead can trace the evidence in the workbench.',
             ('Match authorized freight records and rescheduling emails by shipment and container. The lead adds terminal evidence when a manual check is needed.',
              'Flag conflicting sources, missing material and unconfirmed delivery instead of treating them as settled.',
              'Prepare a versioned brief on the agreed schedule and deliver it through approved channels. Never modify source records, release cargo or file on the customer’s behalf in this workflow.',
              'The lead can review follow-ups, evidence and delivery records. Corrections preserve the original version.'),
             'One exception in the brief (synthetic)',
             (('Conflicting last free day', 'The freight record and rescheduling email show different dates.'),
              ('Morning brief follow-up', 'Keep both sources and mark the date as unconfirmed.'),
              ('Status', 'The operations lead confirms the terminal information before updating the record.'))),
            ('Medical Literature & Intelligence Assistant', 'Go beyond alerts about new papers. See what new evidence may change and trace each conclusion to its source. Researchers keep the final judgment.',
             ('Track approved literature, guideline publishers and study registries by topic.',
              'Compare with previous briefs. Flag conclusions that may need updating, those that remain unchanged and questions still open. Keep the source link, publication date and relevant passage.',
              'Researchers verify the sources and the strength of the evidence before updating the brief. For research and intelligence, not clinical advice.'),
             'Sample evidence alert (synthetic)',
             (('New item', 'A new public study appeared on a tracked topic. Only the abstract has been reviewed.'),
              ('Evidence limit', 'The abstract alone does not establish a change in recommendations.'),
              ('Next step', 'Check the full text and methods before deciding whether to update the brief.'))),
        ),
        'src_label': 'Source',
        'isf': {
            'title': 'ISF countdown (synthetic example)',
            'rows': (('Vessel', 'VESSEL ZZ'), ('Est. lading', 'NOV 26'), ('Filing deadline', '24 hours before lading'), ('Status', 'Documents pending · not filed')),
            'note': 'Synthetic example: not a live run. ISF must be filed electronically via ABI/ACE (per U.S. CBP). We draft, check and watch deadlines; we do not file.',
            'src': '19 CFR § 113.62',
        },
    },
}


def _icon(name):
    paths = {
        'sources': '<path d="M4 5h11l4 4v10H4z M15 5v4h4 M7 12h9 M7 15h7"/>',
        'device': '<rect x="3.5" y="4.5" width="17" height="12" rx="2"/><path d="M12 17v3m-4 0h8M8 11l2 2 4-4"/>',
        'review': '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M8 12l3 3 5-6"/>',
        'arr': '<path d="M4 12h15m-6-6 6 6-6 6"/>',
    }
    return f'<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</svg>'


def add_solutions(pages, lang):
    data = COPY[lang]
    contact = '/en/contact/#contact-email' if lang == 'en' else '/contact/#contact-email'
    freight_page = '/en/freight-assistant/' if lang == 'en' else '/freight-assistant/'
    freight_label = 'Explore the freight forwarding assistant' if lang == 'en' else '查看货代智能助手'
    diagram_title, diagram_label, diagram_steps = data['diagram']
    diagram = ''.join(
        f'<li class="hl-workflow-step"><span class="hl-workflow-icon">{_icon(icon)}</span>'
        f'<span><strong>{escape(label)}</strong><small>{escape(detail)}</small></span></li>'
        for icon, (label, detail) in zip(('sources', 'device', 'review'), diagram_steps)
    )
    isf = data['isf']
    isf_rows = ''.join(f'<div><dt>{escape(label)}</dt><dd>{escape(value)}</dd></div>' for label, value in isf['rows'])
    isf_html = f'''<section class="hl-sample hl-sample--isf" aria-labelledby="hl-sample-isf">
            <div class="hl-sample-title"><span class="hl-sample-icon">{_icon('device')}</span><h4 id="hl-sample-isf">{escape(isf['title'])}</h4></div>
            <dl>{isf_rows}</dl>
            <p class="hl-sample-note">{escape(isf['note'])} {escape(data['src_label'])}：<a href="https://www.ecfr.gov/current/title-19/chapter-I/part-113/section-113.62" target="_blank" rel="noopener noreferrer">{escape(isf['src'])}</a>{'。' if lang == 'zh' else '.'}</p>
          </section>'''
    showcases = []
    for i, (title, summary, steps, sample, rows) in enumerate(data['cards']):
        asset = ('freight', 'medical')[i]
        items = ''.join(f'<li>{escape(step)}</li>' for step in steps)
        notes = ''.join(f'<div><dt>{escape(label)}</dt><dd>{escape(value)}</dd></div>' for label, value in rows)
        extra = ''
        dedicated = f'<p><a class="hl-biz-text" href="{freight_page}">{freight_label} →</a></p>' if i == 0 else ''
        if i == 0:
            from business import COPY as HOME_COPY
            pain_cards = ''.join(
                f'''<article class="hl-pain-card"><p class="hl-pain-index">{n:02} · {escape(domain)}</p><h3>{escape(pain)}</h3><p>{escape(detail)}</p><a class="hl-pain-source" href="{url}" target="_blank" rel="noopener noreferrer">{escape(source)} <span aria-hidden="true">→</span></a></article>'''
                for n, (domain, pain, detail, source, url) in enumerate(HOME_COPY[lang]['pains'], 1)
            )
            extra = f'''<details class="hl-regulatory-evidence"><summary>{escape(data['evidence'])}</summary>
              <div class="hl-regulatory-body"><div class="hl-pain-cards">{pain_cards}</div>{isf_html}</div>
            </details>'''
        showcases.append(f'''<article class="hl-showcase hl-showcase--{asset}" id="hl-example-{asset}">
          <div class="hl-showcase-pair">
            <div class="hl-showcase-copy">
              <p class="hl-kicker"><span>{i + 1:02}</span>{escape(data['industries'][i])}</p>
              <h3>{escape(title)}</h3><p class="hl-showcase-summary">{escape(summary)}</p>
              {dedicated}<details class="hl-example-details"><summary>{escape(data['details'])}</summary><ul class="hl-feature-list">{items}</ul></details>
            </div>
            <section class="hl-sample" aria-labelledby="hl-sample-{asset}">
              <div class="hl-sample-title"><span class="hl-sample-icon">{_icon('sources')}</span><h4 id="hl-sample-{asset}">{escape(sample)}</h4></div>
              <dl>{notes}</dl>
            </section>
          </div>
{walkthrough(lang) if i == 0 else ''}{extra}
        </article>''')
    steps = ''.join(
        f'<li><span class="hl-run-number">{i:02}</span><h3>{escape(heading)}</h3><p>{escape(detail)}</p></li>'
        for i, (heading, detail) in enumerate(data['run_steps'], start=1)
    )
    title = data['title']
    arrow = _icon('arr')
    showcase_html = ''.join(showcases)
    anchors = ''.join(
        f'<a href="#hl-example-{asset}"><span>{i + 1:02}</span>{escape(label)}</a>'
        for i, (asset, label) in enumerate(zip(('freight', 'medical'), data['anchors']))
    )
    body = f'''<div class="hl-solutions">
      <section class="hl-solutions-hero" aria-labelledby="hl-solutions-title">
        <div class="wrap hl-hero-grid">
          <div class="hl-hero-copy">
            <p class="hl-kicker hl-hero-kicker">{escape(data['eyebrow'])}</p>
            <h1 id="hl-solutions-title">{escape(title)}</h1>
            <p class="hl-promise">{escape(data['promise'])}</p>
            <p class="hl-intro">{escape(data['intro'])}</p>
            <div class="hl-actions">
              <a class="hl-action hl-action--primary" href="{contact}">{escape(data['cta'])}{arrow}</a>
              <a class="hl-action hl-action--secondary" href="#hl-showcases">{escape(data['jump'])}<span aria-hidden="true">↓</span></a>
            </div>
          </div>
          <figure class="hl-workflow" id="hl-workflow-diagram" aria-labelledby="hl-workflow-title">
            <figcaption><strong id="hl-workflow-title">{escape(diagram_title)}</strong><a href="{'/en/' if lang == 'en' else '/'}how-it-works/#architecture">{escape(diagram_label)} →</a></figcaption>
            <ol>{diagram}</ol>
          </figure>
        </div>
      </section>
      <section class="wrap hl-showcases" id="hl-showcases" aria-labelledby="hl-showcases-title">
        <h2 id="hl-showcases-title">{escape(data['showcases'])}</h2>
        <nav class="hl-example-anchors" aria-label="{escape(data['showcases'])}">{anchors}</nav>
        {showcase_html}
      </section>
      <section class="hl-run" id="hl-local-run" aria-labelledby="hl-run-title">
        <div class="wrap">
          <p class="hl-kicker">{escape(data['run_kicker'])}</p>
          <h2 id="hl-run-title">{escape(data['run_title'])}</h2>
          <ol class="hl-run-steps">{steps}</ol>
          <div class="hl-deliverables"><h3>{escape(data['delivery'])}</h3><p>{escape(data['scope'])}</p></div>
        </div>
      </section>
      <section class="hl-final" aria-labelledby="hl-final-title">
        <div class="wrap hl-final-grid"><h2 id="hl-final-title">{escape(data['final'])}</h2>
          <a class="hl-action hl-action--primary" href="{contact}">{escape(data['cta'])}{arrow}</a>
        </div>
      </section>
    </div>'''
    pages['solutions'] = (title, body)
