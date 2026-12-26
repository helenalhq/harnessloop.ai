"""Static bilingual shell. Only the browser sees the shipment data."""
from html import escape
import csv
from io import StringIO

SLUG = 'freight-morning-brief'
TITLE = ['免费货代异常晨报生成器｜邮件归票与逐柜核对', 'Free Freight Exception Report & Morning Brief Generator']
DESCRIPTION = [
    '粘贴中英文货代邮件或导入 EML、Excel 台账，逐柜核对免堆截止日、放行与提柜预约。集中处理编号冲突和待归票邮件，免费导出 Excel 异常晨报。',
    'Turn freight emails and an Excel ledger into a daily import exception report. Check Last Free Day, holds and appointments by container. Free local XLSX export.',
]


def worksheet(lang, assets):
    en = lang == 'en'
    base = '/en/' if en else '/'

    def t(zh, english):
        return english if en else zh

    headers = t('订舱号,主单号,分单号,柜号,业务编号,原截止,通知截止,计划提柜,船司,海关,码头,预约,负责人,复核时间,下一步',
                'Booking,MBL,HBL,Container,Job ID,Original LFD,Reported LFD,Pickup date,Carrier,Customs,Terminal,Appointment,Owner,Review by,Next step')
    name = f'freight-ledger-{lang}.csv'
    template = StringIO()
    csv.writer(template, lineterminator='\n').writerow(headers.split(','))
    (assets / name).write_text(template.getvalue(), encoding='utf-8-sig')

    def area(key, title, allowed, placeholder, hint, label):
        icon = ('<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m3 6 9 7 9-7"/>' if key == 'mail' else
                '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M10 9v12"/>')
        multiple = 'multiple' if key == 'mail' else ''
        return f'''<div class="mb-card">
          <div class="mb-line"><label for="mb-{key}"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true">{icon}</svg>{title}</label>
            <button id="mb-open-{key}" type="button">{label} ↑</button>
            <input id="mb-file-{key}" type="file" hidden accept="{allowed}" {multiple} aria-label="{label}">
          </div>
          <p id="mb-hint-{key}">{hint}</p>
          <textarea id="mb-{key}" spellcheck="false" autocomplete="off" autocapitalize="off" autocorrect="off" rows="6" aria-describedby="mb-hint-{key}" placeholder="{escape(placeholder)}"></textarea>
        </div>'''

    title = t('货代异常晨报生成器', 'Freight morning brief')
    mail = area('mail', t('业务邮件', 'Freight emails'), '.txt,.eml',
                t('BOX-A · 船司仍未放行\n免堆截止日延至 2027-05-08\n---\n请确认 BOX-B 的提柜预约。',
                  'BOX-A · Carrier hold still active\nLFD extended to 2027-05-08\n---\nConfirm pickup for BOX-B.'),
                t('粘贴脱敏邮件，多封用单独一行 --- 分隔，最多 20 封。', 'Paste up to 20 redacted emails. Put --- on a separate line between messages.'),
                t('导入 EML / TXT', 'Import EML / TXT'))
    ledger = area('ledger', t('货运台账', 'Shipment ledger'), '.xlsx,.csv,.tsv,.txt',
                  t('订舱号,提单号,柜号,原截止,船司\nBK-20431,BL-031,BOX-A,2027-05-06,未放行\nBK-20431,BL-031,BOX-B,2027-05-06,已放行',
                    'Booking,B/L,Container,Original LFD,Carrier\nBK-20431,BL-031,BOX-A,2027-05-06,hold\nBK-20431,BL-031,BOX-B,2027-05-06,clear'),
                  t('从 Excel 粘贴含表头的数据，每柜一行，最多 500 行。', 'Paste from Excel with column headers. One row per container, up to 500 rows.'),
                  t('导入 Excel / CSV', 'Import Excel / CSV'))
    return title, f'''<div class="wrap morning">
      <div id="mb-intro">
        <div>
          <p class="mb-kicker">{t('免费工具 · 进口操作', 'Free tool · Import operations')}</p>
          <h1>{title}</h1>
          <p>{t('把邮件和台账合成一份交接清单。逐柜核对免堆截止、放行与预约，导出 Excel。', 'Match emails to your ledger, review Last Free Day and pickup holds, then export an Excel exception report.')}</p>
        </div>
        <button id="mb-example" type="button" hidden>
          <svg viewBox="0 0 95 67" width="92" height="66" fill="none" stroke="currentColor" stroke-linejoin="round" stroke-width="1.6" aria-hidden="true">
            <path d="M4 19 33 4l54 9-28 16zM4 19v31l55 12V29M59 62l28-17V13M10 25v21m6-20v22m6-21v22m6-21v22m6-20v22m6-21v22m6-21v22m6-20v21m14-25v22m7-26v22m7-26v22"/>
            <path d="M12 15 67 25M19 11l55 10M26 8l55 9" opacity=".6"/>
          </svg>
          <span><small>{t('4 封邮件 · 3 只柜', '4 emails · 3 containers')}</small>{t('试用示例晨报', 'Try a sample brief')} →</span>
        </button>
      </div>
      <div id="mb-app" hidden>
        <section id="mb-input">
          <div class="mb-line mb-setup">
            <label for="mb-date">{t('核对日（码头当地）','Review date (terminal local)')}<input id="mb-date" type="date" min="1000-01-01" max="9999-12-31"></label>
            <a href="/assets/{name}" download>{t('下载空白台账', 'Blank ledger template')} ↓</a>
          </div>
          <div id="mb-imported" hidden></div>
          <div class="mb-grid">{mail}{ledger}</div>
          <div class="mb-line mb-controls">
            <p>{t('任选一项即可开始。仅在本机浏览器处理，刷新后需重新导入。','Start with either input. Data stays in this tab and clears on refresh.')}</p>
            <div><button id="mb-reset" type="button">{t('清空','Clear')}</button>
              <button id="mb-run" class="mb-primary" type="button">{t('生成异常晨报','Generate brief')} →</button></div>
          </div>
        </section>
        <p id="mb-error" role="alert" hidden></p>
        <p id="mb-info" role="status"></p>
        <section id="mb-report" hidden aria-labelledby="mb-title">
          <div class="mb-line mb-top"><button type="button" id="mb-back">← {t('返回输入','Back to inputs')}</button>
            <span id="mb-mode"></span>
          </div>
          <div class="mb-banner">
            <div class="mb-line">
              <div><p id="mb-meta"></p><h2 tabindex="-1" id="mb-title">{t('货代异常晨报','Freight exception brief')}</h2></div>
              <div class="mb-export"><button type="button" id="mb-copy">{t('复制全文','Copy brief')}</button>
              <button type="button" id="mb-save">{t('导出 Excel','Export Excel')} ↓</button></div>
            </div>
            <div id="mb-counts"></div>
          </div>
          <p id="mb-feedback" role="status"></p>
          <textarea id="mb-fallback" hidden readonly rows="5" aria-label="{t('手动复制晨报','Copy brief manually')}"></textarea>
          <p id="mb-caution">{t('候选货票请对照原信复核。修改会更新本页晨报，导出包含所有待办，不含邮件正文。', 'Verify candidates against the original emails. Edits update this brief. Exports include every item and omit email bodies.')}</p>
          <div class="mb-work">
            <div class="mb-queue">
              <div class="mb-line"><h3 id="mb-list-title">{t('交接清单','Handoff list')}</h3>
                <select id="mb-filter" aria-label="{t('筛选清单','Filter list')}">
                  <option value="all">{t('全部','All')}</option><option value="urgent">{t('优先处理','Urgent')}</option>
                  <option value="loose">{t('待归票','Unassigned')}</option><option value="checks">{t('逐柜核对','Ledger checks')}</option>
                </select></div>
              <div id="mb-list" role="group" aria-labelledby="mb-list-title"></div>
            </div>
            <div id="mb-detail" tabindex="-1"></div>
          </div>
          <p class="mb-limit">{t('本工具不查询实时码头状态，不发送邮件，不授权放行或派车。请保存文件后再离开本页。','No live portal lookup, mail delivery, release or dispatch authorization. Save your report before leaving.')}</p>
          <div class="mb-cta">
            <div><h3>{t('每天都要做这份晨报？','Need this brief every morning?')}</h3>
            <p>{t('了解如何在工作电脑上接入授权邮箱和台账，按时生成待复核清单。','See how to run this review on your work computer with an authorized mailbox and ledger.')}</p></div>
            <a href="{base}contact/#freight-assessment">{t('申请免费流程评估','Request a workflow review')} →</a>
          </div>
        </section>
      </div>
      <noscript><p>{t('请启用 JavaScript 后在本地生成晨报。也可下载模板手动核对。','Enable JavaScript for local processing or use the template below.')}</p></noscript>
      <section class="mb-guide">
        <div><h2>{t('使用说明','How it works')}</h2>
          <a href="/assets/{name}" download>{t('空白台账 CSV','Ledger CSV')} ↓</a>
          <a href="{base}freight-assistant/">{t('进口晨报自动化','Automate your morning brief')} →</a></div>
        <div>
          <details><summary>{t('如何准备邮件和台账？','Which files and columns work?')}</summary>
            <p>{t('邮件支持 UTF-8 文本或带纯文本正文的 EML，每个文件最多 2 MiB，合计最多 6 MiB，提取后共 6 万字符。请先去掉签名和无关回信，附件不参与处理。','Use UTF-8 text or EML with a plain-text part. Limit files to 2 MiB each, 6 MiB total and 60,000 extracted characters. Remove signatures and older replies. Attachments are ignored.')}</p>
            <p>{t('台账支持 XLSX 首张工作表、CSV 和制表符文本，上限 5 MiB、10 万字符。公式请先粘贴为值。推荐表头如下，可删去不用的列，至少保留一列货运编号。','Use the first XLSX sheet, CSV or tab-separated text up to 5 MiB and 100,000 characters. Paste formulas as values first. Keep at least one ID column. Supported headers include the following.')}</p>
            <p><code>{headers}</code></p>
            <p>{t('只有一列提单号可用“提单号”。无表头按订舱号、提单号、柜号、可选业务编号排列。日期用 YYYY-MM-DD。船司和海关填已放行或未放行，码头填可提或不可提，预约填已预约、未预约或无需预约。','A single bill column can use B/L. Without headers use booking, B/L, container and optional job ID. Use YYYY-MM-DD, clear or hold for releases, available or unavailable for terminal, and booked, needed or exempt for appointments.')}</p></details>
          <details><summary>{t('如何处理冲突和未匹配邮件？','What happens to ambiguous emails?')}</summary>
            <p>{t('按完整编号核对，不用客户名猜测。明确列出的同票多柜逐柜显示。缺号、冲突、范围不明的邮件单列，核实后可以手动归票。即使当天没有收到邮件，台账行也会保留。','Full identifiers drive matches. Explicit containers on a shared shipment get individual checks. Missing, conflicting or ambiguous IDs stay separate for manual linking. Ledger rows without an email remain visible.')}</p></details>
          <details><summary>{t('邮件会自动更改放行状态吗？','Can a message clear a hold?')}</summary>
            <p>{t('不会。只有明确归到一行的邮件中带有 LFD 或免堆截止日标签的完整日期，才可能预填为待核实通知。请逐柜核实日期来源、放行及预约。导出包含编号、负责人和手填内容，请妥善保存。','No. A labeled full LFD in a single-row match may prefill an unverified notice. Verify each source, release and appointment before acting. Protect exported IDs, owners and notes.')}</p></details>
          <div class="mb-links"><a href="{base}freight-email-triage/">{t('单独分类邮件','Email triage')} →</a><a href="{base}last-free-day-checker/">{t('单独核对免堆截止','Last Free Day checker')} →</a></div>
        </div>
      </section>
    </div>'''
