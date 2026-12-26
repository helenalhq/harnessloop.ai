"""Bilingual import desk worksheet. The page works as a manual checklist without JS."""
from html import escape

SLUG = 'last-free-day-checker'
TITLE = ['集装箱免堆截止日与放行核对工具', 'Last Free Day & Container Release Checker']
DESCRIPTION = [
    '免费逐柜核对进口集装箱免堆截止日（LFD）、船司放行、海关状态和提柜预约。对照两份日期，生成可复制的交接清单和追问。无需登录，数据仅在浏览器内处理。',
    'Compare Last Free Day (LFD) dates, carrier and customs holds, terminal availability and pickup plans for one or two containers. Free, private, no login.',
]


def checker(lang):
    en = lang == 'en'
    base = '/en/' if en else '/'
    def t(zh, english):
        return english if en else zh

    def field(key, zh, english, choices=None):
        if choices:
            options = ''.join(f'<option value="{value}">{escape(t(cn, us))}</option>'
                              for value, cn, us in choices)
            control = f'<select id="lfd-{key}" data-field="{key}">{options}</select>'
        else:
            control = f'<input type="date" min="1000-01-01" max="9999-12-31" id="lfd-{key}" data-field="{key}" autocomplete="off">'
        return f'<label for="lfd-{key}"><span>{t(zh, english)}</span>{control}</label>'

    pending = ('unknown', '待核实', 'Unverified')
    release = [pending, ('hold', '未放行', 'On hold'), ('clear', '已放行', 'Released')]
    access = [pending, ('hold', '暂不可提', 'Unavailable'), ('clear', '可提柜', 'Available')]
    slots = [pending, ('needed', '待预约', 'Not booked'), ('booked', '已预约', 'Booked'),
             ('exempt', '确认无需预约', 'Not required')]
    sources = [('unknown', '待确认 / 仅有预估日期', 'Unverified / estimate only'),
               ('original', '已核实原截止日适用', 'Recorded LFD verified'),
               ('notice', '已核实通知日期适用', 'Notice LFD verified')]
    title = t('集装箱免堆截止日与放行核对', 'Last Free Day & release checker')
    label = t('逐柜对照免堆日期、放行和预约，生成提柜前的交接清单。', 'Compare storage deadlines, holds and pickup plans for up to two import containers.')
    questions = [
        (t('免堆截止日（LFD）指哪一天？', 'What is the Last Free Day (LFD)?'),
         t('这里指进口重柜在码头免堆期的最后一天。还空柜期限请另行核对。按码头当地日历填写，剩余天数是截止日减核对日，不推算费率、免费天数或闸口时间。',
           'Here it means the last day of free terminal storage for a loaded import container. Check empty returns separately. Days remaining equal the LFD minus your review date, in local calendar days. This tool does not calculate fees, free time or gate hours.')),
        (t('两份日期不同，选哪一天？', 'Which date applies if my sources disagree?'),
         t('先核对柜号、码头和费用项目。保留两份记录，向相关方确认适用日期后再选择。预估日期和延期申请都应留在待确认状态。',
           'Match the container, terminal and charge first. Keep both dates and select one only after checking with the responsible party. Leave estimates and extension requests unverified.')),
        (t('免堆期延长就可以派车吗？', 'Does an extension clear a container for pickup?'),
         t('不能据此派车。例如，同一提单下 A 柜延期，B 柜仍需单独核对。逐柜查看船司和海关放行、码头可提状态、费用及预约窗口。最终以相关方的最新记录为准。',
           'An extension alone cannot authorize pickup. If a notice covers only A, check B separately. Confirm carrier and customs release, terminal availability, charges and appointment window against current records before dispatch.')),
    ]
    explanations = ''.join(f'<details open><summary>{q}</summary><p>{a}</p></details>' for q, a in questions)
    return title, f'''<div class="lfd wrap">
    <div class="lfd-intro">
      <p class="lfd-kicker">{t('免费货代工具','Free freight tool')}</p>
      <h1>{escape(title) if en else '集装箱<span>免堆截止日</span><span>与放行核对</span>'}</h1>
      <p>{label}</p>
    </div>
    <div id="lfd-app" hidden>
      <div class="lfd-bar">
        <div role="group" aria-label="{t('选择集装箱','Choose container')}">
          <button id="lfd-a" type="button" aria-pressed="true">{t('A 柜','Container A')}</button>
          <button id="lfd-b" type="button" aria-pressed="false">+ {t('添加 B 柜','Add B')}</button>
        </div>
        <button id="lfd-sample" type="button" aria-pressed="false">{t('试用双柜示例','Try a two-container example')}</button>
      </div>
      <p id="lfd-demo" hidden>{t('正在编辑虚构示例。切回自己的记录时会保留原有输入。','Editing fictional records. Your own entries stay separate on this page.')}</p>
      <div class="lfd-grid">
        <div class="lfd-sheet">
          <div class="lfd-heading"><h2 id="lfd-label" tabindex="-1">{t('A 柜','Container A')}</h2>
            <button id="lfd-clear" type="button">{t('清空本柜','Clear container')}</button></div>
          <p class="lfd-hint">{t('按码头当地日期填写，请核对设备默认日期。','Use terminal dates. Check the default against local time.')}</p>
          <div class="lfd-fields" role="group" aria-labelledby="lfd-label">
            <label for="lfd-container"><span>{t('柜号（选填）','Container ID (optional)')}</span>
              <input id="lfd-container" type="text" autocomplete="off" spellcheck="false" autocapitalize="characters"
                placeholder="{t('填入后会带入清单和晨报','Include the ID in handoffs and briefs')}">
            </label>
            {field('review', '核对日', 'Review date')}
            {field('pickup', '计划提柜日', 'Planned pickup')}
            {field('original', '原免堆截止日', 'Recorded LFD')}
            {field('notice', '通知截止日（选填）', 'Notice LFD (optional)')}
            {field('source', '已核实的适用日期', 'Verified deadline', sources)}
            {field('carrier', '船司放行', 'Carrier release', release)}
            {field('customs', '海关放行', 'Customs release', release)}
            {field('terminal', '码头可提状态', 'Terminal availability', access)}
            {field('slot', '提柜预约', 'Pickup appointment', slots)}
          </div>
          <p id="lfd-error" role="alert" hidden></p>
          <p class="lfd-hint lfd-local">{t('无需登录，输入仅在浏览器内处理。不会查询码头或船司系统。','No login. Entries stay in your browser. No live terminal or carrier lookup.')}</p>
          <a class="lfd-jump" href="#lfd-result">{t('查看核对结果','See review')} ↓</a>
        </div>
        <section class="lfd-panel" id="lfd-result" tabindex="-1" aria-labelledby="lfd-state">
          <div class="lfd-heading"><p class="lfd-kicker" id="lfd-id"></p>
            <svg viewBox="0 0 104 51" width="96" height="47" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round">
              <path d="M4 12 76 3l24 8v30l-24 7-72-6zM4 12l72 7 24-8M76 19v29M88 15v29M81 21v19m13-23v21"/>
              <path d="M10 17v21m7-20v21m7-20v20m7-20v21m7-20v20m7-19v20m7-19v19m7-19v20m7-19v19" stroke-width="2.8"/>
            </svg>
          </div>
          <div role="status" aria-atomic="true"><h2 id="lfd-state"></h2><p id="lfd-time"></p></div>
          <ul id="lfd-list"></ul>
          <p id="lfd-other" hidden></p>
          <details class="lfd-preview" hidden>
            <summary>{t('预览追问','Preview follow-up')}</summary>
            <p></p>
          </details>
          <p class="lfd-scope">{t('仅供人工复核，不能作为放行凭证或派车指令。','For human review only. This is not a release or dispatch instruction.')}</p>
          <div class="lfd-actions">
            <button type="button" id="lfd-copy">{t('复制交接清单','Copy handoff')}</button>
            <button type="button" id="lfd-ask">{t('复制追问','Copy follow-up')}</button>
            <button type="button" id="lfd-save">{t('下载 TXT','Save TXT')} ↓</button>
          </div>
          <button type="button" id="lfd-brief" disabled></button>
          <p id="lfd-feedback" role="status"></p>
          <a class="lfd-jump" href="#lfd-label">↑ {t('返回修改','Edit entries')}</a>
          <textarea id="lfd-fallback" aria-label="{t('手动复制','Copy manually')}" readonly hidden rows="6"></textarea>
        </section>
      </div>
    </div>
    <noscript><p>{t('启用 JavaScript 可自动核对。也可以按以下步骤逐柜手动检查。','Enable JavaScript for the checker, or review each container manually using the steps below.')}</p></noscript>
    <section class="lfd-method">
      <div><h2>{t('提柜前要核对什么？','Before pickup')}</h2>
        <p>{t('参考资料','References')}</p>
        <a href="https://developer.apmterminals.com/node/56">APM Terminals · {t('进口可提状态','Import availability')}</a>
        <a href="https://losangeles.trapac.com/appointment-policy/">TraPac LA · {t('预约与延期','Appointments & extensions')}</a>
        <a href="https://help.terminal49.com/articles/8676150765-estimated-last-free-day">Terminal49 · {t('预估截止日','Estimated LFD')}</a>
      </div>
      <div>{explanations}</div>
    </section>
    <div class="lfd-links">
      <a href="{base}freight-morning-brief/">{t('免费生成货代异常晨报','Free freight exception brief')} →</a>
      <a href="{base}shipment-exception-management/#dispatch-check">{t('查看双柜对照案例','Compare two containers')} →</a>
      <a href="{base}freight-email-triage/">{t('免费邮件分类与归票','Free email triage tool')} →</a>
      <a href="{base}freight-email-automation/#practice">{t('练习邮件归票','Try the email exercise')} →</a>
      <a href="{base}freight-assistant/">{t('了解进口晨报自动化','Automate your import brief')} →</a>
      <a href="{base}contact/#freight-assessment">{t('申请免费安装评估','Request a setup assessment')} →</a>
    </div>
    </div>'''
