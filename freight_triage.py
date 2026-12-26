"""English and Chinese worksheets for pasted messages and optional local shipment data."""
from html import escape

from freight_practice import RECORDS

SLUG = 'freight-email-triage'
TITLE = ['免费货代邮件分类与归票工具', 'Free Freight Email Triage & Shipment Matching Tool']
DESCRIPTION = [
    '在浏览器中批量分类中英文货代邮件，提取订舱号、提单号和柜号，对照 Excel 台账识别一票多柜、缺号和冲突。免费导出 CSV，无需登录。',
    'Classify freight emails and match booking, bill of lading and container numbers to pasted spreadsheet rows. Flag conflicts and export a CSV. Free, no login.',
]


def worksheet(lang):
    en = lang == 'en'
    base = '/en/' if en else '/'

    def t(zh, english):
        return english if en else zh

    title = t('货代邮件分类与归票', 'Freight email triage & matching')
    sample = [
        t('到港时间确认 · BK-20432\n请核实 BOX-C 的预计到港时间。', 'Arrival update · BK-20432\nCould you confirm the ETA for BOX-C?'),
        t('免堆期变更 · BL-031\n这份延期通知涉及哪只柜？请确认最新免堆截止日。', 'Storage extension · BL-031\nWhich container does the new last free day apply to?'),
        t('船司放行 · BK-20431\n请确认 BOX-C 的扣留是否已解除。', 'Carrier release · BK-20431\nHas the hold on BOX-C been lifted?'),
        t('进口询价\n请报下月上海到长滩的整柜运价。', 'Rate request\nPlease quote a full container from Shanghai to Long Beach next month.'),
    ]
    header = t('订舱号,提单号,柜号', 'Booking,B/L,Container')
    ledger = '\n'.join([header, *[','.join(row[:3]) for row in RECORDS]])
    mail = '\n---\n'.join(sample)
    questions = [
        (t('如何粘贴台账？','How do I paste my spreadsheet?'),
         t('从 Excel 复制三列，依次为订舱号、提单号、柜号。可加第四列业务编号，每柜一行，空列保留分隔符。带表头可调列序或分别提供主单号（MBL）、分单号（HBL）。无编号行将单列提示。支持制表符和单行 CSV，最多 500 行。编号用 3 至 48 个英文字母、数字或分隔符，至少含一位数字。请保留前导零。',
           'Copy three columns from Excel in this order — booking, B/L and container. An optional fourth column holds a job ID. Use one row per container and keep delimiters for blanks. Headers allow separate MBL and HBL columns. Rows without IDs are flagged. Paste up to 500 tab-separated or CSV rows, one record per line. Use 3–48 characters per ID with at least one digit. Keep leading zeros.')),
        (t('怎样判断邮件属于哪一票？','How does shipment matching work?'),
         t('用完整编号逐项核对，忽略大小写。所有识别出的编号只共同指向一行时，才列为唯一候选。明确列出的同票多柜会一起显示，范围不明时请补充柜号。编号分属多票或有编号查不到时，请先核对来源。不会用客户名、相似号码或日期猜测货票。',
           'Each recognized ID is checked in full, ignoring case. Only one row shared by all the IDs can be a single candidate. Explicit containers on one shipment can be grouped. Check the scope of a shared bill. Check mixed or unknown IDs against the source. Names and similar numbers do not determine a match.')),
        (t('分类结果能直接用来回复吗？','Can I act on a category alone?'),
         t('分类使用中英文关键词，可同时标出多类事务。比如“是否已放行”会进入放行类，实际放行状态仍需核实。只粘贴最新来信，删除旧线程、签名和无关编号。不会读取附件、发送回信或修改台账。',
           'English and Chinese keywords may identify several topics. A question about a hold still counts as a release topic. Verify the actual status separately. Paste only the latest message without signatures, quoted history or unrelated IDs. This tool cannot read attachments, send replies or edit your records.')),
    ]
    notes = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
                    for i, (q, a) in enumerate(questions))
    return title, f'''<div class="triage wrap">
      <div class="tr-intro">
        <p class="tr-kicker">{t('免费货代工具','Free freight tool')}</p>
        <h1>{escape(title)}</h1>
        <p>{t('粘贴中英文来信，识别业务类型，再按订舱号、提单号和柜号核对台账。','Sort freight emails by topic and match them to shipments by booking, B/L or container number.')}</p>
      </div>
      <div id="tr-app" hidden>
        <div class="tr-toolbar">
          <span><svg width="16" height="18" viewBox="0 0 18 20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="2" y="8" width="14" height="10" rx="2"/><path d="M5 8V6a4 4 0 0 1 8 0v2m-4 4v3"/></svg>{t('本页处理 · 无需登录','In your browser · No login')}</span>
          <button type="button" id="tr-demo" aria-pressed="false">{t('试用四封示例邮件','Try four sample emails')} →</button>
        </div>
        <p id="tr-sample-note" hidden>{t('正在试用虚构邮件和台账。返回自己的记录即可恢复原先的输入。','Fictional inbox and ledger. Return to your entries to restore your own work.')}</p>
        <template id="tr-example-mail">{escape(mail)}</template>
        <template id="tr-example-rows">{escape(ledger)}</template>
        <div class="tr-grid">
          <div class="tr-input">
            <div class="tr-line">
              <label for="tr-mail">{t('邮件内容','Email text')}</label>
              <button type="button" id="tr-clear">{t('清空','Clear all')}</button>
            </div>
            <p id="tr-mail-hint">{t('粘贴脱敏后的主题和正文。多封邮件用单独一行 --- 分隔，最多 20 封。','Paste a redacted subject and body. Separate up to 20 emails with --- on its own line.')}</p>
            <textarea id="tr-mail" rows="5" autocomplete="off" spellcheck="false" autocorrect="off" autocapitalize="off" aria-describedby="tr-mail-hint" placeholder="{escape(sample[0])}"></textarea>
            <div class="tr-line">
              <label for="tr-ledger">{t('货运台账','Shipment ledger')} <small>{t('选填','Optional')}</small></label>
              <a href="#tr-format">{t('格式说明','Format help')} ↓</a>
            </div>
            <p id="tr-ledger-hint">{t('从 Excel 复制订舱号、提单号、柜号三列。每柜一行。','Paste three columns from Excel — booking, B/L, container. One row per container.')}</p>
            <textarea id="tr-ledger" rows="4" autocomplete="off" spellcheck="false" autocorrect="off" autocapitalize="off" aria-describedby="tr-ledger-hint" placeholder="{escape(ledger)}"></textarea>
            <p id="tr-error" role="alert" hidden></p>
            <button type="button" id="tr-run">{t('分类并归票','Classify &amp; match')} <span aria-hidden="true">→</span></button>
            <p class="tr-small">{t('仅用本地规则。邮件、编号和台账不会上传或保存到网站。','Local rules only. Your emails, IDs and records stay on this page.')}</p>
          </div>
          <section class="tr-review" id="tr-output" tabindex="-1" aria-labelledby="tr-heading">
            <div class="tr-line">
              <p class="tr-kicker" id="tr-heading">{t('归票结果','Match review')}</p>
              <span id="tr-count"></span>
            </div>
            <div id="tr-empty">
              <svg viewBox="0 0 262 81" width="262" height="81" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="M6 25V15h57v9m-49-9V7h57v29h-7" opacity=".55"/>
                <rect x="1" y="25" width="62" height="43" rx="5"/><path d="m4 28 28 21 28-21M4 65l19-23m37 23L41 42"/>
                <path d="M77 45h68" stroke-dasharray="4 6"/><path d="m141 40 6 5-6 5"/>
                <path d="M162 23 232 8l26 11v43l-26 11-70-7zM162 23l70 10 26-14M232 33v40m13-48v42m-7-30v26m14-33v28"/>
                <path d="M170 30v30m8-29v29m8-28v29m8-28v29m8-28v28m8-27v28m8-27v28m8-27v27" stroke-width="3"/>
              </svg>
              <h2>{t('先从一封邮件开始','Start with one email')}</h2>
              <p>{t('只贴邮件，就能查看类别、识别出的编号和跟进建议。加上台账，还能核对候选货票和冲突行。','An email is enough to see topics, references and next steps. Add a ledger to see matching rows and conflicts.')}</p>
              <button id="tr-try" type="button">{t('看一票多柜怎么处理','See a multi-container example')} →</button>
            </div>
            <div id="tr-results" hidden>
              <div id="tr-picker" role="group" aria-label="{t('选择邮件','Select email')}"></div>
              <div role="status" aria-atomic="true">
                <p id="tr-preview"></p>
                <h2 id="tr-state"></h2>
                <p id="tr-reason"></p>
              </div>
              <dl id="tr-facts"></dl>
              <div id="tr-next"></div>
              <div class="tr-actions">
                <button type="button" id="tr-copy">{t('复制本封摘要','Copy summary')}</button>
                <button type="button" id="tr-ask">{t('复制追问','Copy follow-up')}</button>
                <button type="button" id="tr-save">{t('导出全部 CSV','Export all CSV')} ↓</button>
              </div>
              <button type="button" id="tr-brief" hidden>{t('带入异常晨报','Create a morning brief')} ↗</button>
              <p id="tr-feedback" role="status"></p>
              <textarea id="tr-fallback" readonly hidden rows="5" aria-label="{t('手动复制','Manual copy')}"></textarea>
            </div>
            <p class="tr-small">{t('归票建议需人工确认。不会发送邮件或改写台账。','Review suggestions before use. No emails sent or records changed.')}</p>
            <a id="tr-back" class="tr-back" href="#tr-mail">{t('返回修改','Edit entries')} ↑</a>
          </section>
        </div>
      </div>
      <noscript><p>{t('自动分类需要 JavaScript。也可以使用下方的手动核对步骤。','Enable JavaScript to classify emails or use the manual steps below.')}</p></noscript>
      <section class="tr-help" id="tr-format">
        <div><h2>{t('归票方法与限制','Matching rules &amp; limits')}</h2>
          <p>{t('不用台账也能分类。加上台账才能核对具体货票。','Use a ledger when you need a shipment match. Classification works without one.')}</p>
          <a href="{base}freight-morning-brief/">{t('用邮件和台账生成异常晨报','Build a morning brief from emails and a ledger')} →</a>
          <a href="{base}freight-email-automation/#practice">{t('练习三封 Outlook 邮件归票','Practice with three Outlook emails')} →</a>
          <a href="{base}last-free-day-checker/">{t('免费核对免堆截止日与放行','Check Last Free Day and holds')} →</a>
        </div>
        <div>{notes}</div>
      </section>
      <div class="tr-footer">
        <a href="{base}freight-assistant/">{t('了解如何从邮件生成进口晨报','From inbox to import morning brief')} →</a>
        <a href="{base}contact/#freight-assessment">{t('申请免费安装评估','Request a free setup assessment')} →</a>
      </div>
    </div>'''
