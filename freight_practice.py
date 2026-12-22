"""Synthetic import records shared by the two guides and the downloadable handoff."""
import csv
from html import escape

# Booking, bill of lading, container, and the original terminal storage deadline.
RECORDS = (
    ('BK-20431', 'BL-031', 'BOX-A', '06 May'),
    ('BK-20431', 'BL-031', 'BOX-B', '06 May'),
    ('BK-20432', 'BL-032', 'BOX-C', ''),
)
NEW_DATE = '08 May'


def local_date(value, en):
    if not value:
        return 'Unknown' if en else '待核实'
    return value if en else f'5 月 {int(value[:2])} 日'


def brief_name(lang):
    return f'import-morning-brief-{lang}.csv'


def write_brief(assets, lang):
    en = lang == 'en'
    fields = (
        ('Example', 'Booking', 'Bill of lading', 'Container', 'Original storage LFD',
         'Reported storage LFD', 'Carrier status', 'Pickup appointment', 'Evidence',
         'Next check', 'Owner', 'Review by (terminal local time)', 'Status')
        if en else
        ('数据类型', '订舱号', '提单号', '柜号', '原码头免堆截止', '通知中的免堆截止',
         '船司状态', '提柜预约', '依据', '下一步', '负责人', '复核时间（码头当地时间）', '跟进状态'))
    followups = (
        ('Carrier hold', 'Terminal notice 02 + carrier record', 'Verify release, date and appointment'),
        ('Unverified', 'Original ledger BL-031', 'Recheck the original deadline separately'),
        ('Unverified', 'Email 01', 'Confirm ETA with the carrier before replying'),
        ('Unknown', 'Email 03', 'Ask for a booking, bill of lading or container ID')
    ) if en else (
        ('未放行', '码头通知 02 与船司记录', '核对船司放行、适用截止和提柜预约'),
        ('待核实', '原台账 BL-031', '单独复核原截止日'),
        ('待核实', '邮件 01', '向船司核对预计到港时间后再回信'),
        ('未知', '邮件 03', '请发件人补充订舱号、提单号或柜号'))
    with (assets / brief_name(lang)).open('w', newline='', encoding='utf-8-sig') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(fields)
        for i, (booking, bill, box, day) in enumerate((*RECORDS, ('', '', '', ''))):
            carrier, source, check = followups[i]
            writer.writerow([
                'Synthetic' if en else '合成示例', booking, bill, box,
                local_date(day, en) if day else '', local_date(NEW_DATE, en) if i == 0 else '',
                carrier, ('Unverified' if en else '待核实') if box else '', source, check,
                'Import lead' if en else '进口操作负责人', '05 May 10:00' if en else '5 月 5 日 10:00',
                ('To verify' if en else '待复核') if box else ('Unmatched' if en else '待归票')])


# A subject, original message, choices, and the reason for the suggested action.
QUESTIONS = {
    'en': (
        ('Arrival update · BK-20432',
         'Could you confirm the ETA for BOX-C? We haven’t received a revised date.',
         ('Copy the arrival date from BK-20431', 'Match BOX-C and flag the ETA for review', 'Create a new shipment'),
         'The booking and container both point to BK-20432. The message asks for an ETA but supplies no date. Check with the carrier before replying.'),
        ('Storage extension · BL-031',
         'The terminal has extended free storage for BOX-A to 08 May. This change applies to BOX-A only.',
         ('Update both containers on BL-031', 'Mark BOX-A ready for pickup', 'Flag 08 May for BOX-A and keep the carrier hold'),
         'Only BOX-A is named. Save the notice beside the original date. BOX-B keeps its 06 May record. Verify the hold and pickup appointment separately.'),
        ('Northwind · Arrival next week',
         'Could you check our new arrival date? It’s the shipment due next week.',
         ('Ask for a shipment reference', 'Match the first Northwind booking', 'Assign it to both bookings'),
         'Both bookings belong to Northwind. Leave the message unmatched and ask for the booking number, bill of lading or container ID.'),
    ),
    'zh': (
        ('到港时间确认 · BK-20432', '能否帮忙确认 BOX-C 的预计到港时间？我们还没收到新的日期。',
         ('沿用 BK-20431 的到港时间', '归到 BOX-C，标记到港时间待核实', '新建一票货'),
         '订舱号和柜号都指向 BK-20432。来信只是在询问时间，没有提供新日期。先向船司核实，再回复客户。'),
        ('码头免堆延期 · BL-031', '码头已将 BOX-A 的免堆截止延至 5 月 8 日。本次变更仅适用于 BOX-A。',
         ('把 BL-031 下的两柜都改期', '把 BOX-A 标为可提柜', '仅给 BOX-A 记录新日期，保留船司未放行状态'),
         '通知只提到 BOX-A，原日期和延期通知要一起保留。BOX-B 仍按 5 月 6 日跟进。船司放行与提柜预约要分别核实。'),
        ('Northwind · 下周到港', '我们下周到港的那票货，新到港时间定了吗？',
         ('请发件人补充货运编号', '归到 Northwind 的第一票', '同时归到两票'),
         '两票的客户都是 Northwind。先保留为待归票邮件，请对方补充订舱号、提单号或柜号。'),
    ),
}
CORRECT = (1, 2, 0)


def download(lang):
    en = lang == 'en'
    return f'''<div class="brief-download" id="morning-brief">
      <div><strong>{'Import morning brief template' if en else '进口异常晨报模板'}</strong>
      <p>{'Four sample rows for three containers and one unmatched email. Replace the examples in Excel or Sheets.' if en else '含三个柜和一封待归票邮件。用 Excel 或在线表格打开，替换这四行示例即可。'}</p></div>
      <a href="/assets/{brief_name(lang)}" download>{'Download CSV' if en else '下载 CSV 模板'} <span aria-hidden="true">↓</span></a>
    </div>'''


def exercise(lang):
    en = lang == 'en'
    messages = []
    for i, (subject, body, choices, reason) in enumerate(QUESTIONS[lang]):
        options = ''.join(
            f'<button type="button"><span aria-hidden="true">{letter}</span>{escape(label)}</button>'
            for letter, label in zip('ABC', choices))
        messages.append(f'''<div class="mail-case" data-answer="{CORRECT[i]}">
          <div class="mail-count"><span>{f'Email {i+1} of 3' if en else f'第 {i+1} 封，共 3 封'}</span>
          <span aria-hidden="true">{''.join('<i class="active"></i>' if n<=i else '<i></i>' for n in range(3))}</span></div>
          <h3 tabindex="-1" id="case-{i}">{escape(subject)}</h3>
          <p class="mail-body">{escape(body)}</p>
          <div hidden class="mail-choices" role="group" aria-labelledby="case-{i} choice-{i}">
            <p id="choice-{i}">{'What would you do?' if en else '你会怎么处理？'}</p>{options}
          </div>
          <details class="mail-key">
            <summary>{'Show the suggested action' if en else '查看参考做法'}</summary>
            <div tabindex="-1" class="mail-answer">
              <strong>{escape(choices[CORRECT[i]])}</strong>
              <p>{escape(reason)}</p>
            </div>
          </details>
          <button hidden type="button" class="mail-next">{('Next email' if en else '下一封') if i<2 else ('See your results' if en else '查看结果')} →</button>
        </div>''')
    rows = ''.join(f'<tr><td>{book}</td><td>{bill}</td><td>{box}</td></tr>' for book,bill,box,_ in RECORDS)
    return f'''<section class="freight-tool" id="practice" aria-labelledby="practice-title">
      <div class="practice-grid">
        <div class="record-pane">
          <p class="tool-label">{'3 min · Synthetic data' if en else '约 3 分钟 · 合成示例'}</p>
          <h2 id="practice-title">{'Three emails. Which shipment?' if en else '三封邮件，分别归哪一票？'}</h2>
          <p>{'Match each message to the same starting records. No inbox access needed.' if en else '每封邮件都对照同一份初始台账。无需连接邮箱。'}</p>
          <table><caption>Northwind · {'Shipment records' if en else '货运台账'}</caption>
          <thead><tr><th scope="col">{'Booking' if en else '订舱号'}</th><th scope="col">{'B/L' if en else '提单号'}</th><th scope="col">{'Container' if en else '柜号'}</th></tr></thead>
          <tbody>{rows}</tbody></table>
          <p class="record-note">{'Free storage ends 06 May for BOX-A and BOX-B. The carrier still has a hold on BOX-A.' if en else 'BOX-A 和 BOX-B 原免堆截止均为 5 月 6 日。船司仍未放行 BOX-A。'}</p>
        </div>
        <div class="inbox">{''.join(messages)}
          <div class="mail-result" hidden>
            <p class="tool-label">{'Review complete' if en else '三封邮件已复核'}</p>
            <h3 tabindex="-1"></h3>
            <ol></ol>
            <a class="mail-next" href="{'/en/' if en else '/'}shipment-exception-management/#dispatch-check">{'Compare BOX-A and BOX-B' if en else '对照两柜的跟进结果'} →</a>
            <button type="button">{'Start over' if en else '重新练习'}</button>
          </div>
        </div>
      </div>
      {download(lang)}
    </section>'''


def comparison(lang):
    en = lang == 'en'
    cards = []
    for index, (_, _, box, date) in enumerate(RECORDS[:2]):
        rows = (
            ('Original storage LFD' if en else '原免堆截止', local_date(date, en)),
            ('Terminal notice' if en else '码头新通知', local_date(NEW_DATE, en) if index == 0 else ('No change reported' if en else '未提及此柜')),
            ('Carrier release' if en else '船司放行', (('On hold' if en else '未放行') if index == 0 else ('Unverified' if en else '待核实'))))
        instruction = (('Verify release and appointment before dispatch.' if en else '派车前，确认船司放行和码头预约。'),
                       ('Keep the original deadline and check pickup status.' if en else '沿用原截止日期，单独核实提柜状态。'))[index]
        cells = ''.join(f'<div><dt>{key}</dt><dd>{value}</dd></div>' for key,value in rows)
        cards.append(f'<div class="box-record"><h3>{box}</h3><dl>{cells}</dl><p>{instruction}</p></div>')
    return f'''<section class="freight-tool" id="dispatch-check" aria-labelledby="dispatch-title">
      <div class="dispatch">
        <div class="dispatch-head"><p class="tool-label">BL-031 · {'Synthetic example' if en else '合成示例'}</p>
          <h2 id="dispatch-title">{'One bill of lading, two different follow-ups' if en else '同一张提单，两个柜怎么跟进？'}</h2></div>
        <div class="box-grid">{''.join(cards)}</div>
      </div>
      {download(lang)}
    </section>'''
