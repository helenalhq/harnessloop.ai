"""Business-first landing and contact layout. Contact controls are reused, not reimplemented."""
from html import escape
from refine import system
from intake import intake_form, ENABLED

COPY = {
    'zh': {
        'tag': 'HarnessLoop · 为你的业务构建 AI 助手',
        'hero': ('接通业务系统，', '让 AI 助手越用越好。'),
        'lead': '从一条业务流程开始。我们接通你授权的系统，把流程跑在你选定的设备上。日常纠错变成可验证的改进，是否上线由你决定。',
        'cta': '提交你的需求' if ENABLED else '讨论你的业务场景',
        'demo_cta': '试用两个场景演示',
        'brief_cta': '下载晨报样例（PDF）',
        'pains_kicker': '以货代为例 · 每个数字都可点击核查',
        'pains_title': '漏掉一个期限，代价是确定的。',
        'pains': (
            ('ISF 申报', '错过 24 小时截止线', 'ISF 须在装船前至少 24 小时申报；逾期未申报，每次违规可被处以 $5,000（美元）定额赔偿金。', '来源：美国海关与边境保护局 · 19 CFR § 113.62', 'https://www.ecfr.gov/current/title-19/chapter-I/part-113/section-113.62'),
            ('滞期费与滞箱费账单', '只有 30 天争议窗口', '账单须在最后一次收费后 30 个日历日内开出，被收费方有至少 30 个日历日可以争议。往来记录就是证据。', '来源：美国联邦海事委员会 · 最终规则', 'https://www.fmc.gov/articles/fmc-publishes-final-rule-on-detention-and-demurrage-billing-practices/'),
            ('进口申报', '逾期按日计征滞报金', '自运输工具申报进境之日起第 15 日起按日征收，日征收金额为计税价格的 0.5‰，起征点为人民币 50 元。', '来源：海关总署令第 128 号（2024 年第 273 号令修正）', 'https://www.customs.gov.cn/customs/302249/302266/302267/356554/index.html'),
        ),
        'deliver': '从接通系统，到把助手持续做好',
        'flow': (
            ('描述一项任务', '说清现在怎么做、哪里最费时。不需要先共享业务数据。'),
            ('接系统，跑通流程', '用约定的样例把输入、处理、交付和出错后的接手跑一遍，再安装到你的设备。'),
            ('用真实反馈改进下一版', '每次纠正成为候选改进，经独立验证和你批准后进入下一版。'),
        ),
        'sector': '两个例子 · 同一种定制方法',
        'examples': '先看助手怎么干活。',
        'examples_lead': '你把任务讲清楚，我们按你的资料、流程和审批方式定制。',
        'node_labels': ('授权资料', '你的助手', '可交付结果'),
        'delivery_label': '你拿到什么',
        'improve_label': '它怎么变好',
        'improve_steps': ('你的纠正', '独立验证', '你批准', '下一版'),
        'cards': (
            ('货代智能助手', '不再挨个系统找进口待办。',
             '把货运台账和改期邮件归到同一票、同一柜。日期有冲突，交给负责人核对。',
             ('货运台账 / 业务邮箱', '归票 / 核对 / 汇总', '晨报与接手清单'),
             '免堆截止冲突 · 待负责人确认',
             '专机运行；客服在 Outlook 或 Teams 收晨报，负责人查看依据'),
            ('医学文献及情报管理助手', '新文献来了，结论要不要改？',
             '人工追来源、对简报、找原文，费时又难追溯。',
             ('文献 / 指南 / 旧简报', '对照 / 标注 / 溯源', '证据提示'),
             '仅读到摘要 · 需核对全文',
             '研究员工作站：文献助手 + 简报模板 + 复核记录'),
        ),
        'synthetic': '合成示例',
        'card_link': '看完整示例与输出',
        'tail': '你的业务不在上面？',
        'tail_link': '从一项具体任务开始',
        'video_label': 'HarnessLoop 演示视频（中文，55 秒）',
        'video_note': '动画演示，含配音；使用合成数据，不含真实货物。',
        'video_link': '在 GitHub 上打开',
        'video_play': '播放 55 秒视频',
        'video_failed': '视频暂时无法加载。',
        'proof': '我们的工作方法',
        'method': '先看结果，再决定要不要扩大范围。',
        'method_detail': '助手背后是一套我们叫作 Harness 的系统：上下文、工具、流程和检查，让模型按你的标准可靠地干活。先用约定样本验证输出有没有出处、未知有没有标出、复核能不能接得上，再决定要不要扩大范围。',
        'approach': '了解工作原理',
        'demo': '查看数据工厂演示',
        'show_demo': '展开一个合成示例',
        'next': '你想先解决哪件事？',
        'final_copy': '不需要先共享业务数据。用几句话说清任务、目前的难点，以及怎样才算做好。我们会和你一起判断，哪个环节最值得先做。',
        'contact_tag': '联系合作',
        'contact_title': '从一件具体的业务任务开始。',
        'contact_lead': '告诉我们你希望助手做什么、哪一步最费时，以及仍需由谁判断。初次联系请只用不含敏感信息的描述。',
        'engagement': '来信之后怎么推进',
        'brief_toggle': '不知道怎样描述？整理一份本地需求简报',
        'contact_steps': (
            ('描述任务', '说清目前怎么做、问题在哪，以及希望得到什么输出。'),
            ('一起确认范围', '约定能用的资料、设备和权限，哪些步骤必须人工复核，以及如何验收。'),
            ('验证以后再扩大', '用约定样本核对输出和复核记录，再决定是否扩大范围。'),
        ),
    },
    'en': {
        'tag': 'AI ASSISTANTS BUILT FOR YOUR OPERATIONS',
        'hero': ('AI assistants built', 'for real work.'),
        'lead': 'We connect your approved tools and run your workflow on a device you choose. Feedback from real work becomes tested improvements you decide whether to release.',
        'cta': 'Tell us what you need' if ENABLED else 'Discuss your workflow',
        'demo_cta': 'Explore the demos',
        'brief_cta': 'Get a sample morning brief',
        'pains_kicker': 'TAKE FREIGHT FORWARDING · EVERY NUMBER, CHECKABLE AT THE SOURCE',
        'pains_title': 'A missed deadline has a known price.',
        'pains': (
            ('ISF FILING', 'Miss the 24-hour deadline', 'ISF must be filed at least 24 hours before lading. Miss it, and liquidated damages of USD 5,000 apply per violation.', 'Source: U.S. CBP · 19 CFR § 113.62', 'https://www.ecfr.gov/current/title-19/chapter-I/part-113/section-113.62'),
            ('D&D INVOICES', 'A 30-day window to dispute', 'Carriers must bill within 30 calendar days of the last charge, and you have at least 30 days to dispute. Your records are your evidence.', 'Source: U.S. FMC · final rule on D&D billing', 'https://www.fmc.gov/articles/fmc-publishes-final-rule-on-detention-and-demurrage-billing-practices/'),
            ('ENTRY ERRORS', 'Up to 4× the unpaid duty', 'Gross negligence under 19 U.S.C. § 1592 means 4× the underpaid duty — or 40% of dutiable value where no revenue is lost.', 'Source: 19 U.S.C. § 1592', 'https://www.law.cornell.edu/uscode/text/19/1592'),
        ),
        'deliver': 'From connected systems to a better assistant',
        'flow': (
            ('Describe one task', 'How it is done today and where it costs the most time. No business data needed yet.'),
            ('Connect your systems and run the workflow', 'We test the workflow, its outputs and its handoffs on agreed examples, then set it up on your device.'),
            ('Improve it with feedback from real work', 'Each correction becomes a candidate change that reaches the next version only after independent validation and your approval.'),
        ),
        'sector': 'TWO BUSINESSES · ONE TAILORED APPROACH',
        'examples': 'See the work, not just the promise.',
        'examples_lead': 'You describe the task. We tailor the assistant to your sources, workflow and approvals.',
        'node_labels': ('APPROVED SOURCES', 'YOUR ASSISTANT', 'WHAT COMES OUT'),
        'delivery_label': 'WHAT YOU RECEIVE',
        'improve_label': 'HOW IT IMPROVES',
        'improve_steps': ('Your correction', 'Independent validation', 'Your approval', 'Next version'),
        'cards': (
            ('Freight Forwarding Assistant', 'Start with the import follow-ups that need attention.',
             'Match freight records and rescheduling emails to the same shipment and container. Send conflicts to the operations lead.',
             ('Freight records / operations inbox', 'Match / cross-check / summarize', 'Morning brief & follow-ups'),
             'Last free day conflicts · Lead to verify',
             'Runs on a designated computer. Staff receive the brief in Outlook or Teams; the lead can trace the evidence.'),
            ('Medical Literature & Intelligence Assistant', 'A new paper is out. Does the brief change?',
             'Tracking sources, comparing briefs and finding passages by hand.',
             ('Papers / guidance / briefs', 'Compare / flag / cite', 'Evidence alert'),
             'Abstract only · Review full text',
             'On the workstation: assistant + brief templates + review records'),
        ),
        'synthetic': 'SYNTHETIC',
        'card_link': 'See the full example and output',
        'tail': 'Your work is not on this list?',
        'tail_link': 'Start with one task',
        'video_label': 'HarnessLoop demo video (English, 55 seconds)',
        'video_note': 'Animated walkthrough with voice-over, using synthetic data (no real shipments).',
        'video_link': 'Open on GitHub',
        'video_play': 'Play the 55-second video',
        'video_failed': 'The video could not be loaded.',
        'proof': 'HOW WE WORK',
        'method': 'Check the result before expanding the scope.',
        'method_detail': 'Behind the assistant sits what we call a harness: the context, tools, workflow and checks that make a model do reliable work to your standard. We first verify on agreed examples that outputs have sources, uncertainty is flagged and review handoffs work, then decide whether to expand.',
        'approach': 'Explore the approach',
        'demo': 'See the data factory demo',
        'show_demo': 'Open a synthetic example',
        'next': 'What would you start with?',
        'final_copy': 'No need to share business data. Tell us what the task is, what’s difficult today and what a good result would look like. We’ll help identify the best place to start.',
        'contact_tag': 'CONTACT',
        'contact_title': 'Start with one real task.',
        'contact_lead': 'Tell us what you need the assistant to do, what takes the most time and where a person needs to decide. Keep initial enquiries free of sensitive information.',
        'engagement': 'What happens after you write',
        'brief_toggle': 'Not sure how to describe it? Prepare a local brief',
        'contact_steps': (
            ('Describe the task', 'Tell us how it works today, where it breaks down and what output you need.'),
            ('Agree on scope', 'Define allowed sources, devices, permissions, review steps and acceptance criteria.'),
            ('Check it before expanding', 'Review outputs and run records against agreed samples before deciding whether to go further.'),
        ),
    },
}


# The walkthrough videos are public release assets of the HarnessLoop media repository.
VIDEO_RELEASE = 'https://github.com/helenalhq/media/releases/tag/v1.0'
VIDEO = {lang: f'https://github.com/helenalhq/media/releases/download/v1.0/demo-55s-{lang}.mp4' for lang in ('zh', 'en')}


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
           sizes="(max-width: 700px) 92vw, 52vw" width="1160" height="773" fetchpriority="high" alt="">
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
    demo = '#hl-home-solutions'
    brief = '/assets/sample-brief-zh.pdf' if lang == 'zh' else '/assets/sample-brief.pdf'
    flow = ''.join(
        f'<li><span aria-hidden="true">{n:02}</span><div><strong>{escape(label)}</strong><p>{escape(description)}</p></div></li>'
        for n, (label, description) in enumerate(c['flow'], 1)
    )
    cards, choices = [], []
    for asset, (industry, headline, pain, nodes, sample, delivery) in zip(('freight', 'medical'), c['cards']):
        target = prefix + ('freight-assistant/' if asset=='freight' else 'solutions/#hl-sample-' + asset)
        case_id = 'hl-case-' + asset
        choices.append(f'<button type="button" id="hl-switch-{asset}" data-case-open aria-controls="{case_id}" aria-pressed="false"><span aria-hidden="true">{len(choices)+1:02}</span>{escape(industry)}</button>')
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
            <h3 id="hl-home-example-{lang}-{asset}">{escape(headline)}</h3><p class="hl-home-card-pain">{escape(pain)}</p>
            <ol class="hl-example-flow">{''.join(steps)}</ol>
            <p class="hl-home-delivery">{_example_icon('device')}<span><small>{escape(c['delivery_label'])}</small><strong>{escape(delivery)}</strong></span></p>
            <a class="hl-biz-text" href="{target}">{escape(c['card_link'])} <span aria-hidden="true">→</span></a>
          </div>{trace_output(lang, asset)}
          <a class="hl-case-inquiry" href="{contact}#contact-email">{'聊聊类似的业务流程' if lang == 'zh' else 'Discuss a similar workflow'} <span aria-hidden="true">→</span></a>
        </article>''')
    industries = ''.join(cards)
    improvements = ''.join(f'<li>{escape(step)}</li>' for step in c['improve_steps'])
    demonstration = system(lang == 'en')
    # Nothing is downloaded from GitHub until the visitor presses play.
    github_link = f'''<a href="{VIDEO_RELEASE}" target="_blank" rel="noopener noreferrer">{escape(c['video_link'])} <span aria-hidden="true">→</span></a>'''
    player = f'''<div class="hl-hero-media">
          <div class="hl-video-frame"><video controls playsinline preload="none" width="1920" height="1080" poster="/assets/demo-poster-{lang}.webp" aria-label="{escape(c['video_label'])}" data-play="{escape(c['video_play'])}"><source src="{VIDEO[lang]}" type="video/mp4">{escape(c['video_link'])}</video></div>
          <p class="hl-video-failed hidden">{escape(c['video_failed'])} {github_link}</p>
          <p class="hl-video-note">{escape(c['video_note'])} {github_link}</p>
        </div>
'''
    hero_main, hero_accent = map(escape, c['hero'])
    if lang == 'zh':
        hero_accent = hero_accent.replace('AI 助手', '<span class="hl-no-break">AI 助手</span>')
    art = loop_art(lang)
    return f'''<div class="hl-business hl-home">
      <section class="hl-biz-hero" aria-labelledby="hl-home-title">
        <div class="wrap hl-biz-hero-grid"><div>
          <p class="hl-biz-kicker">{escape(c['tag'])}</p><h1 id="hl-home-title">{hero_main} <em>{hero_accent}</em></h1>
          <p class="hl-biz-lead">{escape(c['lead'])}</p><div class="hl-biz-actions">
            <a class="hl-biz-button" href="{contact}">{escape(c['cta'])} <span aria-hidden="true">→</span></a>
            <a class="hl-biz-secondary" href="{demo}">{escape(c['demo_cta'])} <span aria-hidden="true">→</span></a>
          </div></div>{art}</div>
      </section>
      <section class="wrap hl-home-flow" aria-labelledby="hl-home-flow-title"><p class="hl-biz-kicker" id="hl-home-flow-title">{escape(c['deliver'])}</p><ol>{flow}</ol></section>
      <section class="wrap hl-home-solutions" id="hl-home-solutions" aria-labelledby="hl-home-examples-title">
        <p class="hl-biz-kicker">{escape(c['sector'])}</p><h2 id="hl-home-examples-title">{escape(c['examples'])}</h2>
        <p class="hl-home-lead">{escape(c['examples_lead'])}</p>
        <div class="hl-case-showroom" data-case-showroom>
          <div class="hl-case-selector" role="group" aria-label="{'切换演示场景' if lang == 'zh' else 'Choose a demo'}" data-case-selector hidden>{''.join(choices)}</div>
          <div class="hl-home-cards">{industries}</div>
        </div>
        <p class="hl-case-more"><a class="hl-biz-text" href="{prefix}solutions/">{'浏览完整解决方案' if lang == 'zh' else 'Browse the full solutions'} <span aria-hidden="true">→</span></a></p>
        <div class="hl-home-improve"><span class="hl-home-improve-icon">{_example_icon('loop')}</span><div><p>{escape(c['improve_label'])}</p><ol>{improvements}</ol></div></div>
        <p class="hl-home-tail">{escape(c['tail'])} <a href="{contact}">{escape(c['tail_link'])} <span aria-hidden="true">→</span></a></p>
      </section>
      <section class="hl-home-method" id="hl-home-method" aria-labelledby="hl-home-method-title">
        <div class="wrap"><p class="hl-biz-kicker">{escape(c['proof'])}</p><h2 id="hl-home-method-title">{escape(c['method'])}</h2>
          <p>{escape(c['method_detail'])}</p>
          <div class="hl-biz-actions"><a class="hl-biz-text" href="{prefix}how-it-works/">{escape(c['approach'])} <span aria-hidden="true">→</span></a>
          <a class="hl-biz-text" href="{prefix}data-factory/">{escape(c['demo'])} <span aria-hidden="true">→</span></a>
          <a class="hl-biz-text" href="{brief}">{escape(c['brief_cta'])} <span aria-hidden="true">↓</span></a></div>
          <details class="hl-home-proof"><summary>{escape(c['show_demo'])}</summary>{demonstration}</details>
        </div>
      </section>
      <section class="hl-studio-video"><div class="wrap hl-video-layout">
        <div><p class="hl-biz-kicker">{'产品演示 · 55 秒' if lang == 'zh' else 'PRODUCT WALKTHROUGH · 55 SEC'}</p>
          <h2>{'看一个工作流怎么跑。' if lang == 'zh' else 'See a workflow in action.'}</h2></div>{player}
      </div></section>
      <section class="hl-biz-final"><div class="wrap hl-biz-final-grid"><div><h2>{escape(c['next'])}</h2><p>{escape(c['final_copy'])}</p></div><a class="hl-biz-button" href="{contact}">{escape(c['cta'])} <span aria-hidden="true">→</span></a></div></section>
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
    return f'''<div class="hl-business hl-contact">
      <section class="hl-biz-hero" aria-labelledby="hl-contact-title"><div class="wrap hl-contact-hero">
        <p class="hl-biz-kicker">{escape(c['contact_tag'])}</p>
        <h1 id="hl-contact-title">{escape(c['contact_title'])}</h1><p class="hl-biz-lead">{escape(c['contact_lead'])}</p>
      </div></section>
      <section class="wrap hl-contact-grid" aria-label="{escape(c['engagement'])}">
        <div class="hl-engagement">
          <div class="contact-address" id="contact-email">{email}
            <p class="hl-email-prompt">{'邮件里写三件事就够：想做什么、现在卡在哪儿、希望交付什么。请不要附敏感资料。' if lang == 'zh' else 'Three things are enough: what the assistant should do, where the work gets stuck, and what output you need. Please leave out sensitive material.'}</p>
          </div>
          <h2>{escape(c['engagement'])}</h2><ol>{steps}</ol>
        </div>
        <div class="hl-contact-primary">{intake_form(lang)}<details class="box hl-contact-brief"><summary>{escape(c['brief_toggle'])}</summary><div class="hl-contact-brief-body">{tool}</div></details></div>
      </section>{suffix}
    </div>'''
