"""Business-first landing and contact layout. Contact controls are reused, not reimplemented."""
from html import escape
from refine import system
from landing import home_hero
from architecture import architecture
from intake import intake_form, ENABLED
from sources import MEDIA_RELEASES, VIDEO_RELEASE, VIDEO_TAG
from services import home_services, diagnosis_link

COPY = {
    'zh': {
        'cta': '申请业务流程诊断',
        'brief_cta': '下载晨报样例（PDF）',
        'pains_kicker': '货代实务 · 附原始出处',
        'pains_title': '哪些期限需要人工核对？',
        'pains': (
            ('ISF 申报', '装船前至少 24 小时', '对于适用的美国海运进口，ISF 中的 8 项数据通常须在装船前至少 24 小时申报。违规可能产生每次 $5,000（美元）的约定赔偿金。', '来源：美国海关与边境保护局 · ISF 申报时间', 'https://www.help.cbp.gov/s/article/Article-1868?language=en_US'),
            ('滞期费与滞箱费账单', '至少 30 个日历日', '按美国联邦海事委员会的规定，被收费方至少有 30 个日历日提出减免或退款请求。请保留账单和往来记录。', '来源：美国联邦海事委员会 · 最终规则', 'https://www.fmc.gov/articles/fmc-publishes-final-rule-on-detention-and-demurrage-billing-practices/'),
            ('进口申报', '逾期按日计征滞报金', '自运输工具申报进境之日起第 15 日起按日征收，日征收金额为计税价格的 0.5‰，起征点为人民币 50 元。', '来源：海关总署令第 128 号（2024 年第 273 号令修正）', 'https://www.customs.gov.cn/customs/302249/302266/302267/356554/index.html'),
        ),
        'deliver': '如何交付你的助手',
        'flow': (
            ('诊断流程', '和一线人员走查任务、依赖、权限与风险，约定可衡量的业务目标。'),
            ('验证试点', '用代表性样本及并行运行核验结果，确认出错时由谁接手。'),
            ('交付与进化', '验收后部署；收集错例、运行回归测试，后续改动由你批准。'),
        ),
        'sector': '业务示例',
        'examples': '从货代跟单到文献复核',
        'examples_lead': '选一个示例，查看助手依据哪些资料、交付什么，以及哪一步需要你复核。',
        'node_labels': ('授权资料', '你的助手', '可交付结果'),
        'delivery_label': '你拿到什么',
        'improve_label': '它怎么变好',
        'improve_steps': ('你的纠正', '独立验证', '你批准', '下一版'),
        'cards': (
            ('货代智能助手', '今天，哪一柜需要跟进？',
             '助手把{mail}，再按柜号{check}。有冲突时交给负责人确认。',
             ('货运台账 / 业务邮箱', '归票 / 核对 / 汇总', '晨报与接手清单'),
             '免堆截止冲突 · 待负责人确认',
             '进口流程示例：专机运行；可评估内部投递，负责人查看依据'),
            ('医学文献及情报管理助手', '新文献来了，结论要不要改？',
             '助手把新文献和旧简报逐条对照，标出原文出处和需要复核的结论。',
             ('文献 / 指南 / 旧简报', '对照 / 标注 / 溯源', '证据提示'),
             '仅读到摘要 · 需核对全文',
             '研究员工作站：文献助手 + 简报模板 + 复核记录'),
        ),
        'synthetic': '合成示例',
        'card_link': '看完整示例与输出',
        'tail': '你的业务不在上面？',
        'tail_link': '从一项具体任务开始',
        'video_label': '从货代晨报到客户回信（中文，54 秒）',
        'video_note': '合成数据 · 中文配音及字幕',
        'video_link': '在 GitHub 上查看',
        'video_play': '播放视频',
        'video_failed': '视频暂时无法加载。',
        'proof': '我们的工作方法',
        'method': '如何判断助手做对了？',
        'method_detail': '先选一份你熟悉的样本，核对三件事。结果能追到原文吗？缺失的信息标出来了吗？谁复核过，能查到吗？确认这些都符合要求，再扩大使用范围。',
        'approach': '了解工作原理',
        'demo': '查看数据工厂演示',
        'show_demo': '展开一个合成示例',
        'next': '你想先解决哪件事？',
        'final_copy': '不需要先共享业务数据。用几句话说清任务、目前的难点，以及怎样才算做好。我们会和你一起判断，哪个环节最值得先做。',
        'contact_tag': '联系合作',
        'contact_title': '从一件具体的业务任务开始。',
        'contact_lead': '告诉我们你希望助手做什么、哪一步最费时，以及仍需由谁判断。初次联系请只用不含敏感信息的描述。',
        'engagement': '来信之后怎么推进',
        'brief_toggle': '起草需求邮件',
        'contact_steps': (
            ('免费初次沟通', '描述任务、当前瓶颈，或者一个反复出现的错误；暂无需发送业务资料。'),
            ('付费诊断与小范围试点', '先明确交付物、范围、风险与报价，获得同意后才进行；用授权样本验证是否值得继续。'),
            ('正式交付与持续迭代', '只有验收通过才扩大范围，约定人工接管、运行监测、回归与回退。不达标可调整或停止。'),
        ),
    },
    'en': {
        'cta': 'Request a workflow diagnosis',
        'brief_cta': 'Get a sample morning brief',
        'pains_kicker': 'FREIGHT OPERATIONS · SOURCE DOCUMENTS',
        'pains_title': 'Which deadlines need a second look?',
        'pains': (
            ('ISF FILING', 'At least 24 hours before loading', 'For covered U.S. ocean imports, eight ISF data elements are generally due at least 24 hours before lading. Violations may incur USD 5,000 in liquidated damages each.', 'Source: U.S. CBP · ISF filing deadlines', 'https://www.help.cbp.gov/s/article/Article-1868?language=en_US'),
            ('D&D INVOICES', 'At least 30 calendar days', 'Under the U.S. FMC rule, the billed party has at least 30 calendar days to request a fee reduction, waiver or refund. Keep the invoice and related messages.', 'Source: U.S. FMC · final rule on D&D billing', 'https://www.fmc.gov/articles/fmc-publishes-final-rule-on-detention-and-demurrage-billing-practices/'),
            ('ENTRY ERRORS', 'Review errors before filing', 'For gross negligence, the penalty cap is the lesser of domestic value or 4× the potential loss in duties, taxes and fees. If duty assessment is unaffected, the cap is 40% of dutiable value.', 'Source: 19 U.S.C. § 1592', 'https://www.law.cornell.edu/uscode/text/19/1592'),
        ),
        'deliver': 'How we set up your assistant',
        'flow': (
            ('Diagnose the workflow', 'Walk through the real task with operators and agree on dependencies, permissions, risks and measurable outcomes.'),
            ('Validate a pilot', 'Use representative samples and parallel runs to check results and agree on the exception owner.'),
            ('Deploy and improve', 'Deploy after acceptance; capture failures, run regression checks and let you approve future changes.'),
        ),
        'sector': 'WORKFLOW EXAMPLES',
        'examples': 'From shipment follow-up to literature review',
        'examples_lead': 'Choose an example to see the sources, the output and the decision that needs your review.',
        'node_labels': ('APPROVED SOURCES', 'YOUR ASSISTANT', 'WHAT COMES OUT'),
        'delivery_label': 'WHAT YOU RECEIVE',
        'improve_label': 'HOW IT IMPROVES',
        'improve_steps': ('Your correction', 'Independent validation', 'Your approval', 'Next version'),
        'cards': (
            ('AI Assistant for Freight Forwarders', 'Which containers need attention today?',
             'The assistant {mail} and {check} for each container. The operations lead reviews any conflicts.',
             ('Freight records / operations inbox', 'Match / cross-check / summarize', 'Morning brief & follow-ups'),
             'Last free day conflicts · Lead to verify',
             'Import workflow example: runs on a designated computer, with traceable evidence and optional internal delivery.'),
            ('Medical Literature & Intelligence Assistant', 'A new paper is out. Does the brief change?',
             'Compare new papers with an existing brief and flag the passages a researcher needs to check.',
             ('Papers / guidance / briefs', 'Compare / flag / cite', 'Evidence alert'),
             'Abstract only · Review full text',
             'On the workstation: assistant + brief templates + review records'),
        ),
        'synthetic': 'SYNTHETIC',
        'card_link': 'See the full example and output',
        'tail': 'Have a different workflow?',
        'tail_link': 'Start with one task',
        'video_label': 'From morning brief to customer reply (English, 54 seconds)',
        'video_note': 'English audio and captions · synthetic data',
        'video_link': 'View on GitHub',
        'video_play': 'Play video',
        'video_failed': 'The video could not be loaded.',
        'proof': 'HOW WE WORK',
        'method': 'How do you know it works?',
        'method_detail': 'Start with a sample you know well. Can you trace each answer to a source? Are missing details flagged? Can you see who reviewed the work? Check all three before expanding to more tasks.',
        'approach': 'Explore the approach',
        'demo': 'See the data factory demo',
        'show_demo': 'Open a synthetic example',
        'next': 'What would you start with?',
        'final_copy': 'No need to share business data. Tell us what the task is, what’s difficult today and what a good result would look like. We’ll help identify the best place to start.',
        'contact_tag': 'CONTACT',
        'contact_title': 'Start with one real task.',
        'contact_lead': 'Tell us what you need the assistant to do, what takes the most time and where a person needs to decide. Keep initial enquiries free of sensitive information.',
        'engagement': 'What happens after you write',
        'brief_toggle': 'Draft an inquiry',
        'contact_steps': (
            ('Free initial discussion', 'Describe the task, bottleneck or recurring failure. No business records are required at this stage.'),
            ('Paid diagnostic and scoped pilot', 'Agree the deliverables, boundaries, risks and quote first. Validate with authorized representative samples before committing to deployment.'),
            ('Production delivery and continuous improvement', 'Expand only after acceptance. Agree on handoff, monitoring, regression and rollback; adjust or stop if the pilot misses its criteria.'),
        ),
    },
}


def _example_icon(name):
    paths = {
        'freight': '<path d="M3 15h18l-2 4H6z M6 15V8h12v7 M9 8V5h6v3 M9 11h.01 M12 11h.01 M15 11h.01"/>',
        'medical': '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H11v16H6.5A2.5 2.5 0 0 0 4 21.5z M20 5.5A2.5 2.5 0 0 0 17.5 3H13v16h4.5a2.5 2.5 0 0 1 2.5 2.5z"/>',
        'sources': '<path d="M8 3h8l4 4v10H8z M16 3v5h4 M8 21H4V7h4 M11 12h6 M11 15h5"/>',
        'assistant': '<path d="m12 3 1.7 5.3L19 10l-5.3 1.7L12 17l-1.7-5.3L5 10l5.3-1.7z M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>',
        'output': '<path d="M6 3h8l4 4v14H6z M14 3v5h4 M9 15l2 2 4-5"/>',
        'device': '<rect x="4" y="4" width="16" height="12" rx="2"/><path d="M2 20h20 M9 20l1-4h4l1 4"/>',
        'loop': '<path d="M20 7h-5V2 M4 17h5v5 M5.1 9a8 8 0 0 1 13.2-3L20 7 M4 17l1.7 1A8 8 0 0 0 18.9 15"/>',
        'arrow': '<path d="M4 12h16m-6-6 6 6-6 6"/>',
    }
    return f'<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</svg>'


def loop_art(lang):
    zh = lang == 'zh'
    return f'''<figure class="hl-loop-art" aria-hidden="true">
      <img src="/assets/hl-loop-sculpture.webp" srcset="/assets/hl-loop-sculpture-sm.webp 590w, /assets/hl-loop-sculpture.webp 1160w"
           sizes="(max-width: 700px) 90vw, 33vw" width="1160" height="773" loading="lazy" alt="">
      <span class="hl-loop-mark hl-loop-mark--top">01 <i></i> {'运行工作流' if zh else 'RUN THE WORK'}</span>
      <span class="hl-loop-mark hl-loop-mark--bottom">02 <i></i> {'核验后迭代' if zh else 'TEST THE CHANGE'}</span>
    </figure>'''


def trace_output(lang, asset):
    if asset == 'freight':
        title = '进口待办晨报' if lang == 'zh' else 'Import operations brief'
        label = '免堆截止' if lang == 'zh' else 'Last free day'
        status = '两条来源不一致' if lang == 'zh' else 'Conflicting sources'
        rows = (('货运台账', '原截止记录'), ('改期邮件', '同柜的新截止通知')) if lang == 'zh' else (
            ('Shipment record', 'Original deadline'), ('Rescheduling email', 'New deadline for the same container'))
        outcome = '并列原始来源，交负责人核对后再更新。' if lang == 'zh' else 'Keep both sources and ask the lead to verify before updating.'
    else:
        title = '医学文献证据提示' if lang == 'zh' else 'Literature evidence alert'
        label = '新论文与现有简报' if lang == 'zh' else 'New paper vs. current brief'
        status = '全文待核' if lang == 'zh' else 'Full text needed'
        rows = (('新论文', '目前只看到摘要'), ('现有简报', '保留当前结论与引用')) if lang == 'zh' else (
            ('New publication', 'Only the abstract is available'), ('Current brief', 'Keep its conclusion and citation'))
        outcome = '标记待核，读到全文前不更新结论。' if lang == 'zh' else 'Flag for review; no change to the brief until the full text is checked.'
    evidence = ''.join(f'<div><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>' for k, v in rows)
    return f'''<div class="hl-case-output">
      <div class="hl-case-caption"><span>{'输出样例' if lang == 'zh' else 'OUTPUT PREVIEW'}</span><span>{'合成示例' if lang == 'zh' else 'SYNTHETIC EXAMPLE'}</span></div>
      <p class="hl-case-title">{escape(title)}</p>
      <div class="hl-case-signal">{_example_icon('output')}<span>{escape(label)}</span><b>{escape(status)}</b></div>
      <dl>{evidence}</dl><p class="hl-case-decision">{_example_icon('loop')}<span>{escape(outcome)}</span></p>
    </div>'''


def home_body(lang):
    c = COPY[lang]
    prefix = '/en/' if lang == 'en' else '/'
    contact = prefix + 'contact/'
    assessment = contact + '#freight-assessment'
    assessment_label = '申请免费安装评估' if lang == 'zh' else 'Request a free setup assessment'
    brief = '/assets/sample-brief-zh.pdf' if lang == 'zh' else '/assets/sample-brief.pdf'
    flow = ''.join(
        f'<li><span aria-hidden="true">{n:02}</span><div><strong>{escape(label)}</strong><p>{escape(description)}</p></div></li>'
        for n, (label, description) in enumerate(c['flow'], 1)
    )
    cards, choices = [], []
    for asset, (industry, headline, pain, nodes, sample, delivery) in zip(('freight', 'medical'), c['cards']):
        target = prefix + ('freight-assistant/' if asset=='freight' else 'solutions/#hl-sample-' + asset)
        inquiry = assessment if asset == 'freight' else contact + '#contact-email'
        inquiry_label = assessment_label if asset == 'freight' else ('聊聊类似的业务流程' if lang == 'zh' else 'Discuss a similar workflow')
        case_id = 'hl-case-' + asset
        short_label = ('货代跟单' if asset == 'freight' else '医学文献') if lang == 'zh' else ('Freight forwarding' if asset == 'freight' else 'Literature review')
        summary = escape(pain)
        if asset == 'freight':
            mail = 'Outlook 邮件归到对应货票' if lang == 'zh' else 'matches Outlook emails to shipments'
            check = '核对免堆截止和放行状态' if lang == 'zh' else 'checks free time and carrier holds'
            summary = summary.format(
                mail=f'<a href="{prefix}freight-email-automation/">{mail}</a>',
                check=f'<a href="{prefix}shipment-exception-management/">{check}</a>')
            tool = '免费核对免堆截止日与放行状态' if lang == 'zh' else 'Free LFD and release checker'
            triage = '邮件分类与归票' if lang == 'zh' else 'Email triage and matching'
            brief_label = '免费生成异常晨报' if lang == 'zh' else 'Create a free exception report'
            summary += f' <a href="{prefix}freight-morning-brief/">{brief_label} →</a> · <a href="{prefix}freight-email-triage/">{triage} →</a> · <a href="{prefix}last-free-day-checker/">{tool} →</a>'
        choices.append(f'<button type="button" id="hl-switch-{asset}" data-case-open aria-controls="{case_id}" aria-pressed="false"><span aria-hidden="true">{len(choices)+1:02}</span>{short_label}</button>')
        steps = []
        for i, (label, value) in enumerate(zip(c['node_labels'], nodes)):
            icon = ('sources', 'assistant', 'output')[i]
            arrow = '' if i == 0 else f'<span class="hl-example-arrow" aria-hidden="true">{_example_icon("arrow")}</span>'
            result = '' if i < 2 else f'<span class="hl-example-sample"><b>{escape(c["synthetic"])}</b>{escape(sample)}</span>'
            steps.append(f'''<li class="hl-example-node hl-example-node--{i}">{arrow}<span class="hl-example-node-icon">{_example_icon(icon)}</span>
              <small>{escape(label)}</small><strong>{escape(value)}</strong>{result}</li>''')
        cards.append(f'''<article class="hl-home-card hl-home-card--{asset}" id="{case_id}" data-case-panel aria-labelledby="hl-home-example-{lang}-{asset}">
          <div class="hl-home-card-content">
            <div class="hl-home-card-heading"><span class="hl-home-card-icon">{_example_icon(asset)}</span><p class="hl-biz-kicker">{escape(industry)}</p></div>
            <h3 id="hl-home-example-{lang}-{asset}">{escape(headline)}</h3><p class="hl-home-card-pain">{summary}</p>
            <ol class="hl-example-flow">{''.join(steps)}</ol>
            <p class="hl-home-delivery">{_example_icon('device')}<span><small>{escape(c['delivery_label'])}</small><strong>{escape(delivery)}</strong></span></p>
            <a class="hl-biz-text" href="{target}">{escape(c['card_link'])} <span aria-hidden="true">→</span></a>
          </div>{trace_output(lang, asset)}
          <a class="hl-case-inquiry" href="{inquiry}">{escape(inquiry_label)} <span aria-hidden="true">→</span></a>
        </article>''')
    industries = ''.join(cards)
    improvements = ''.join(f'<li>{escape(step)}</li>' for step in c['improve_steps'])
    demonstration = system(lang == 'en')
    video = f'{MEDIA_RELEASES}/download/{VIDEO_TAG}/freight-brief-{lang}.mp4'
    video_link = f'''<a href="{VIDEO_RELEASE}" target="_blank" rel="noopener noreferrer">{escape(c['video_link'])} <span aria-hidden="true">→</span></a>'''
    player = f'''<div class="hl-hero-media">
          <div class="hl-video-frame"><video controls playsinline loading="lazy" preload="none" width="1920" height="1080" poster="/assets/demo-poster-{lang}.webp" aria-label="{escape(c['video_label'])}" data-play="{escape(c['video_play'])}"><source src="{video}" type="video/mp4">{video_link}</video></div>
          <p class="hl-video-failed hidden">{escape(c['video_failed'])} <a href="{prefix}demo/">{'体验交互演示' if lang == 'zh' else 'Try the interactive demo'}</a></p>
          <p class="hl-video-note">{escape(c['video_note'])} {video_link}</p>
        </div>
'''
    return f'''<div class="hl-business hl-home">
      {home_hero(lang)}
      {home_services(lang)}
      <section class="wrap hl-home-flow" aria-labelledby="hl-home-flow-title"><p class="hl-biz-kicker" id="hl-home-flow-title">{escape(c['deliver'])}</p><ol>{flow}</ol></section>
      <section class="wrap hl-home-solutions" id="hl-home-solutions" aria-labelledby="hl-home-examples-title">
        <p class="hl-biz-kicker">{escape(c['sector'])}</p><h2 id="hl-home-examples-title">{escape(c['examples'])}</h2>
        <p class="hl-home-lead">{escape(c['examples_lead'])}</p>
        <div class="hl-case-showroom" data-case-showroom>
          <div class="hl-case-selector" role="group" aria-label="{'切换演示场景' if lang == 'zh' else 'Choose a demo'}" data-case-selector hidden>{''.join(choices)}</div>
          <div class="hl-home-cards">{industries}</div>
        </div>
        <p class="hl-case-more"><a class="hl-biz-text" href="#walkthrough">{'看 54 秒演示' if lang == 'zh' else 'Watch the 54-second demo'} <span aria-hidden="true">↓</span></a><a class="hl-biz-text" href="{prefix}solutions/">{'查看全部业务示例' if lang == 'zh' else 'Explore all examples'} <span aria-hidden="true">→</span></a></p>
        <div class="hl-home-improve"><span class="hl-home-improve-icon">{_example_icon('loop')}</span><div><p>{escape(c['improve_label'])}</p><ol>{improvements}</ol></div></div>
        <p class="hl-home-tail">{escape(c['tail'])} <a href="{contact}">{escape(c['tail_link'])} <span aria-hidden="true">→</span></a></p>
      </section>
      {architecture(lang)}
      <section class="hl-studio-video" id="walkthrough"><div class="wrap hl-video-layout">
        <div><p class="hl-biz-kicker">{'产品演示 · 54 秒' if lang == 'zh' else 'PRODUCT DEMO · 54 SEC'}</p>
          <h2>{'从货代晨报到客户回信' if lang == 'zh' else 'From morning brief to reply'}</h2>
          <p>{'船期还没确认，该怎么回客户？看看助手如何标出未知信息，等你复核草稿。进口晨报标准版专注异常跟进，不会自动给客户发信。' if lang == 'zh' else 'A customer asks about a sailing date the carrier hasn’t confirmed. Watch how the assistant flags the gap and drafts a reply for review. The standard import brief tracks exceptions and sends no customer emails.'}</p>
          <a class="hl-biz-text" href="{assessment}">{escape(assessment_label)} <span aria-hidden="true">→</span></a></div>{player}
      </div></section>
      <section class="hl-home-method" id="hl-home-method" aria-labelledby="hl-home-method-title">
        <div class="wrap"><p class="hl-biz-kicker">{escape(c['proof'])}</p><h2 id="hl-home-method-title">{escape(c['method'])}</h2>
          <p>{escape(c['method_detail'])}</p>
          {loop_art(lang)}
          <div class="hl-biz-actions"><a class="hl-biz-text" href="{prefix}how-it-works/">{escape(c['approach'])} <span aria-hidden="true">→</span></a>
          <a class="hl-biz-text" href="{prefix}data-factory/">{escape(c['demo'])} <span aria-hidden="true">→</span></a>
          <a class="hl-biz-text" href="{brief}">{escape(c['brief_cta'])} <span aria-hidden="true">↓</span></a></div>
          <details class="hl-home-proof"><summary>{escape(c['show_demo'])}</summary>{demonstration}</details>
        </div>
      </section>
      <section class="hl-biz-final"><div class="wrap hl-biz-final-grid"><div><h2>{escape(c['next'])}</h2><p>{escape(c['final_copy'])}</p></div>{diagnosis_link(lang,"hl-biz-button")}</div></section>
    </div>'''


def contact_body(prepared, lang):
    c = COPY[lang]
    _, marker, rest = prepared.partition('<div class="contact-address">')
    if not marker:
        raise ValueError('Expected the existing contact address panel')
    email, _, rest = rest.partition('</div>')
    _, marker, rest = rest.partition('<div class="box">')
    if not marker:
        raise ValueError('Expected the existing local brief panel')
    tool, suffix = rest.rsplit('</div></section>', 1)
    if 'id="brief-form"' not in tool or 'id="copy-email"' not in email or '<noscript>' not in suffix:
        raise ValueError('Expected intact local brief, email and no-JavaScript fallback')
    steps = ''.join(
        f'<li class="hl-engagement-step"><span aria-hidden="true">{n:02}</span><div><h3>{escape(heading)}</h3><p>{escape(detail)}</p></div></li>'
        for n, (heading, detail) in enumerate(c['contact_steps'], start=1)
    )
    form = intake_form(lang)
    brief_open = '' if form else ' open'
    if lang == 'zh':
        freight = (
            '申请货代智能助手安装评估',
            '请简述进口任务、现用系统和验收标准。不要填写客户资料。',
            '评估免费。请在生成草稿后检查并发送邮件。',
            '货代智能助手｜安装评估申请',
            '例如：汇总免堆截止冲突',
            '例如：3 人用台账和 Outlook 跟单，经常漏看改期。',
            '例如：每条异常同时显示台账日期、邮件日期和来源。'
        )
    else:
        freight = (
            'Request a Freight Assistant setup assessment',
            'Describe one import task, your systems and what a good result looks like. Omit customer details.',
            'Assessment is free. Review and send the email after you create the draft.',
            'Freight Assistant | Setup assessment request',
            'Flag conflicting deadlines',
            'Our team checks Outlook and a shipment register. We miss date changes.',
            'Example: Each exception shows both dates and their sources.'
        )
    head, prompt, boundary, subject, task, pain, criteria = map(escape, freight)
    freight_attrs = f'id="freight-assessment" data-freight-subject="{subject}" data-freight-task="{task}" data-freight-pain="{pain}" data-freight-criteria="{criteria}"'
    freight_note = f'<div class="notice" data-freight-note hidden><h3>{head}</h3><p>{prompt}</p><p>{boundary}</p></div>'
    return f'''<div class="hl-business hl-contact">
      <section class="hl-biz-hero" aria-labelledby="hl-contact-title"><div class="wrap hl-contact-hero"><div>
        <p class="hl-biz-kicker">{escape(c['contact_tag'])}</p>
        <h1 id="hl-contact-title">{escape(c['contact_title'])}</h1><p class="hl-biz-lead">{escape(c['contact_lead'])}</p>
        </div>
          <div class="contact-address" id="contact-email">{email}</div>
      </div></section>
      <section class="wrap hl-contact-grid" id="workflow-diagnosis" aria-label="{escape(c['engagement'])}">
        <div class="hl-engagement">
          <h2>{escape(c['engagement'])}</h2><ol>{steps}</ol>
        </div>
        <div class="hl-contact-primary">{form}<details class="box hl-contact-brief" {freight_attrs}{brief_open}><summary>{escape(c['brief_toggle'])}</summary><div class="hl-contact-brief-body">{freight_note}{tool}</div></details></div>
      </section>{suffix}
    </div>'''
