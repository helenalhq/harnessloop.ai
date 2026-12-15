"""Three-act interactive demo page: synthetic morning brief, approval card, audit trail.

All content is synthetic and clearly labelled. Edits and review decisions are held in the current document:
no backend, no form, no data collection. The only script is demo.js, which appends
audit rows in memory and writes status text via textContent.
"""


def _ships(en):
    ecfr = 'https://www.ecfr.gov/current/title-19/chapter-I/part-113/section-113.62'
    fmc = 'https://www.fmc.gov/articles/fmc-publishes-final-rule-on-detention-and-demurrage-billing-practices/'
    if en:
        return (
            ('alert', 'VESSEL ZZ · PO-11892', 'ISF filing — 4 hr 20 min left; 2 items missing: consignee tax ID, port-of-lading code', '19 CFR § 113.62', ecfr),
            ('warn', 'BK-20415 · Invoice #D-1104', 'D&amp;D dispute window — 12 days left; 5 records archived', 'FMC final rule', fmc),
            ('warn', 'BK-20431', 'Customer asks for the ETD — date unconfirmed; a reply draft waits for your review', 'Unknown flagged, not guessed', None),
            ('ok', 'BK-20388', 'Document check — 14 fields aligned to their source lines; no anomalies', 'Checked', None),
            ('ok', 'BK-20375', 'Duty pre-classification — suggestion reviewed and archived; nothing to do', 'Archived', None),
            ('ok', 'BK-20361', 'Booking confirmation — space confirmed; documents complete', 'Confirmed', None),
        )
    return (
        ('alert', 'VESSEL ZZ · PO-11892', 'ISF 申报 — 距截止 4 小时 20 分，缺 2 项：收货人税号、装货港代码', '19 CFR § 113.62', ecfr),
        ('warn', 'BK-20415 · 账单 #D-1104', '滞期费与滞箱费争议窗口 — 还剩 12 天，已归档 5 份往来记录', 'FMC 最终规则', fmc),
        ('warn', 'BK-20431', '客户催问预计开船时间 — 日期未确认，回复草稿已生成，等你审批', '不猜测 · 标出未知', None),
        ('ok', 'BK-20388', '单据核对 — 14 个字段已对齐来源行，无异常', '已核对', None),
        ('ok', 'BK-20375', '关税预归类 — 建议已复核并归档，无需跟进', '已归档', None),
        ('ok', 'BK-20361', '订舱确认 — 舱位已确认，资料齐全', '已确认', None),
    )


def add_demo(pages, lang):
    en = lang == 'en'
    prefix = '/en/' if en else '/'
    contact = prefix + 'contact/'
    assessment = contact + '#freight-assessment'
    package = prefix + 'freight-assistant/#freight-plan'
    email_guide = prefix + 'freight-email-automation/'
    if en:
        banner = 'Synthetic data · Interactive demo · No real shipments'
        kicker = 'INTERACTIVE DEMO · ABOUT 3 MINUTES'
        title = 'Review a freight reply.'
        lead = 'A customer needs a departure date. Start with the morning brief, review the draft for BK-20431 and find your decision in the review history.'
        acts = (('01', 'Brief'), ('02', 'Review draft'), ('03', 'Review history'))
        a1 = ('01 · MORNING BRIEF', 'Which shipment needs a reply?',
              'Of the six items in this brief, three need attention. BK-20431 has a reply waiting for review.')
        a2 = ('02 · REPLY DRAFT', 'Review the reply to BK-20431',
              'The departure date is still unconfirmed. Read the proposed reply, then approve, edit or reject it.')
        review = ('HUMAN REVIEW', 'Who does what before sending?', (
            ('Source', 'The carrier has not confirmed a departure date.'),
            ('Assistant', 'Drafts a cautious holding reply; never invents an ETD.'),
            ('You', 'Nothing is sent until you approve it in your mail client.'),
        ))
        a3 = ('03 · REVIEW HISTORY', 'See the review history for this shipment',
              'Each row shows when a decision was made, its source and the action taken. Review the draft above to add your decision to the table.')
        brief_mast = ('Morning brief · Synthetic example', 'NO. 004')
        brief_meta = ('Wednesday, 25 November 2026', 'Runs locally; data never leaves your device')
        stats = (('6', 'items summarized'), ('3', 'anomalies flagged'), ('1', 'draft awaiting approval'))
        a2_head = ('Reply draft · BK-20431', 'Date unconfirmed')
        draft_label = 'Draft email · Not sent'
        draft_rows = (('From', 'You (not sent)'), ('To', 'shipper@example.com'), ('Subject', 'Re: BK-20431 estimated departure'))
        draft_body = 'Hello, regarding the estimated departure of BK-20431, we are checking with the carrier and will update you as soon as it is confirmed.'
        buttons = (('approve', 'Approve'), ('edit', 'Edit'), ('reject', 'Reject'), ('reset', 'Reset demo'))
        notice_default = 'Your decision is recorded in this page. The demo sends no email.'
        log_headers = ('Time', 'Source', 'Judgment', 'Action')
        seed = (
            ('08:00:12', 'System · Brief v004', 'Automatic', 'Aggregated 6 items; flagged 3 anomalies'),
            ('08:00:14', 'System · Brief v004', 'Automatic', 'Drafted reply: BK-20431 ETD (date unconfirmed)'),
        )
        a3_note = 'Synthetic demo records, held only in this page. Refresh clears them.'
        final_h = 'Start with your import workflow.'
        final_p = 'This demo shows how a reply draft gets reviewed. The US$2,500 standard setup covers one import workflow: match shipment emails to records, flag exceptions and assign follow-up. It does not send customer emails. Assessment is free; no payment is needed to ask.'
        exit_text = 'How Outlook emails are matched to shipments'
        offer_text = 'See what the US$2,500 package includes'
        cta = 'Request a free setup assessment'
    else:
        banner = '合成数据 · 交互演示 · 非真实货物'
        kicker = '交互演示 · 约 3 分钟'
        title = '亲手复核一封货代回信。'
        lead = '客户想确认开船日期。先翻一眼晨报，再复核 BK-20431 的回复草稿，查看这票货的复核记录。'
        acts = (('01', '晨报'), ('02', '复核草稿'), ('03', '复核记录'))
        a1 = ('01 · 晨报', '今天哪票货需要回复？',
              '晨报里共有 6 项动态，3 项需要留意。BK-20431 有一封草稿等你审批。')
        a2 = ('02 · 回复草稿', '复核 BK-20431 的回复草稿',
              '船公司还没有确认开船日期。读完助手拟好的回信，你可以批准、编辑或拒绝这封草稿。')
        review = ('人工复核', '发出回信之前，谁负责什么？', (
            ('来源', '船公司尚未确认开船日期。'),
            ('助手', '只起草谨慎的跟进回复，不编造预计开船时间。'),
            ('你', '在你的邮件客户端里批准之前，不会发出任何内容。'),
        ))
        a3 = ('03 · 复核记录', '查看这票货的复核记录',
              '每行记录保留时间、来源、判断和动作。在上一步处理草稿后，你可以在表里找到自己的决定。')
        brief_mast = ('晨报 · 合成示例', 'NO. 004')
        brief_meta = ('2026 年 11 月 25 日 · 星期三', '本地运行，数据未离开你的设备')
        stats = (('6 项', '状态汇总'), ('3 处', '异常标记'), ('1 封', '草稿待审批'))
        a2_head = ('回复草稿 · BK-20431', '日期未确认')
        draft_label = '草稿邮件 · 未发送'
        draft_rows = (('发件人', '你（未发送）'), ('收件人', 'shipper@example.com'), ('主题', 'Re: BK-20431 预计开船时间'))
        draft_body = '您好，关于 BK-20431 的预计开船时间，我们正在与船公司确认，一旦确定会第一时间回复您。'
        buttons = (('approve', '批准发送'), ('edit', '编辑'), ('reject', '拒绝'), ('reset', '重置演示'))
        notice_default = '你的决定只记在本页。演示不会发送邮件。'
        log_headers = ('时间', '来源', '判断', '动作')
        seed = (
            ('08:00:12', '系统 · 晨报 v004', '自动', '汇总 6 项状态，标记 3 处异常'),
            ('08:00:14', '系统 · 晨报 v004', '自动', '生成回复草稿：BK-20431 预计开船时间（日期未确认）'),
        )
        a3_note = '以上为合成演示记录，只存在于当前页面，刷新即清空。'
        final_h = '先从你的进口操作流程开始。'
        final_p = '本示例演示如何复核回信草稿。US$2,500 标准版交付一条进口流程：货代邮件归票、标出异常并交给负责人跟进，不对外发信。安装评估免费，无需先付款。'
        exit_text = 'Outlook 货代邮件怎么归票'
        offer_text = '查看 US$2,500 标准版包含什么'
        cta = '申请免费安装评估'

    # The three flagged rows are exactly the three anomalies and the single draft in the
    # stats above; keep the counts, the dots and the seed audit rows in step.
    ships = ''.join(
        f'''<div class="hl-demo-ship"><span class="dot dot--{status}" aria-hidden="true"></span><div><strong>{label}</strong><p>{detail}</p></div>{f'<a class="hl-demo-chip" href="{url}" target="_blank" rel="noopener noreferrer">{chip} <span aria-hidden="true">→</span></a>' if url else f'<span class="hl-demo-chip">{chip}</span>'}</div>'''
        for status, label, detail, chip, url in _ships(en)
    )
    stats_html = ''.join(f'<div><b>{number}</b><span>{name}</span></div>' for number, name in stats)
    acts_html = ''.join(f'<a href="#hl-demo-act-{i}"><span aria-hidden="true">{number}</span>{name}</a>' for i, (number, name) in enumerate(acts, 1))
    buttons_html = ''.join(f'<button type="button" class="hl-demo-btn hl-demo-btn--{action}" data-demo-action="{action}">{label}</button>' for action, label in buttons)
    review_html = ''.join(f'<li><strong>{label}</strong><span>{detail}</span></li>' for label, detail in review[2])
    draft_fields = ''.join(f'<div><dt>{key}</dt><dd>{value}</dd></div>' for key, value in draft_rows)
    seed_html = ''.join(f'<tr><td>{time}</td><td>{source}</td><td>{judgment}</td><td>{action}</td></tr>' for time, source, judgment, action in seed)
    headers_html = ''.join(f'<th scope="col">{header}</th>' for header in log_headers)
    next_draft = 'Review the BK-20431 draft' if en else '复核 BK-20431 的草稿'
    see_log = 'View review history' if en else '查看这票货的复核记录'
    a3_note_para = f'<p class="hl-demo-note">{a3_note}</p>'
    body = f'''<div class="hl-business hl-demo">
      <div class="hl-demo-banner">{banner}</div>
      <section class="hl-demo-hero" aria-labelledby="hl-demo-title"><div class="wrap">
        <p class="hl-biz-kicker">{kicker}</p>
        <h1 id="hl-demo-title">{title}</h1>
        <p class="hl-demo-lead">{lead}</p>
        <nav class="hl-demo-acts" aria-label="{('Demo steps' if en else '演示步骤')}">{acts_html}</nav>
      </div></section>
      <section class="wrap hl-demo-act" id="hl-demo-act-1" aria-labelledby="hl-demo-a1-title">
        <p class="hl-biz-kicker">{a1[0]}</p><h2 id="hl-demo-a1-title">{a1[1]}</h2><p class="hl-demo-lead">{a1[2]}</p>
        <div class="hl-demo-brief">
          <div class="hl-demo-brief-head"><strong>{brief_mast[0]}</strong><span class="tag">{brief_mast[1]}</span></div>
          <div class="hl-demo-brief-meta"><span>{brief_meta[0]}</span><span>{brief_meta[1]}</span></div>
          <div class="hl-demo-stats">{stats_html}</div>
          <div class="hl-demo-ships">{ships}</div>
        </div>
        <a class="hl-demo-next" href="#hl-demo-act-2">{next_draft} →</a>
      </section>
      <section class="wrap hl-demo-act" id="hl-demo-act-2" aria-labelledby="hl-demo-a2-title">
        <p class="hl-biz-kicker">{a2[0]}</p><h2 id="hl-demo-a2-title">{a2[1]}</h2><p class="hl-demo-lead">{a2[2]}</p>
        <div class="hl-demo-act2-grid">
          <div class="hl-demo-follow">
            <div class="hl-demo-follow-head"><strong>{a2_head[0]}</strong><span class="tag">{a2_head[1]}</span></div>
            <div class="hl-demo-draft">
              <div class="hl-demo-draft-head"><span>{draft_label}</span><span>{('Synthetic correspondence' if en else '合成往来邮件')}</span></div>
              <dl class="hl-demo-draft-fields">{draft_fields}</dl>
              <p id="draft-text">{draft_body}</p>
              <div id="draft-editor" hidden>
                <label for="draft-input">{('Edit reply' if en else '编辑回复内容')}</label>
                <textarea id="draft-input" rows="4" maxlength="1200" required></textarea>
                <div class="editor-actions"><button class="hl-demo-btn" type="button" id="save-draft">{('Save draft' if en else '保存草稿')}</button>
                <button class="hl-demo-btn" type="button" id="cancel-edit">{('Cancel' if en else '取消')}</button></div>
              </div>
            </div>
            <noscript><p class="hl-demo-note">{('You can read the sample reply and review history. Enable JavaScript to try a review decision.' if en else '你可以阅读示例回信和复核记录。启用 JavaScript 后可体验审批。')}</p></noscript>
            <div class="hl-demo-actions" id="draft-actions" hidden>{buttons_html}</div>
            <p class="hl-demo-notice" id="hl-demo-notice" role="status" aria-live="polite">{notice_default}</p>
          </div>
          <aside class="hl-demo-review" aria-label="{review[0]}">
            <p>{review[0]}</p><h3>{review[1]}</h3><ol>{review_html}</ol>
          </aside>
        </div>
        <div class="hl-demo-exit"><a class="hl-demo-next" href="#hl-demo-act-3">{see_log} →</a><a class="hl-biz-text" href="{email_guide}">{exit_text} <span aria-hidden="true">→</span></a></div>
      </section>
      <section class="wrap hl-demo-act" id="hl-demo-act-3" aria-labelledby="hl-demo-a3-title">
        <p class="hl-biz-kicker">{a3[0]}</p><h2 id="hl-demo-a3-title">{a3[1]}</h2><p class="hl-demo-lead">{a3[2]}</p>
        <div class="hl-demo-log-wrap" role="region" aria-label="{('Sample review history' if en else '合成复核记录')}">
          <table class="hl-demo-log" aria-label="{('Sample review history' if en else '合成复核记录')}">
            <thead><tr>{headers_html}</tr></thead>
            <tbody id="hl-demo-log" data-seed="2">{seed_html}</tbody>
          </table>
        </div>
        {a3_note_para}
      </section>
      <section class="hl-demo-final"><div class="wrap hl-demo-final-grid"><div>
        <h2>{final_h}</h2><p>{final_p}</p>
        <a class="hl-biz-text" href="{package}">{offer_text} <span aria-hidden="true">→</span></a>
      </div><a class="hl-biz-button" href="{assessment}">{cta} <span aria-hidden="true">→</span></a></div></section>
    </div>'''
    pages['demo'] = ('演示' if not en else 'Demo', body)
