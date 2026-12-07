from html import escape
from freight_workflow import walkthrough
from intake import ENABLED

PAGES = {
'zh': (
 '货代晨报自动化',
 '把进口待办整理成一份晨报，发到客服每天用的地方。',
 '货运台账、改期邮件、免堆截止与待确认事项不用再各处翻。我们按你的业务配置货代智能助手，把当天该跟进的票和柜、信息来源，以及谁该接手整理到一起。',
 '从一个流程开始：进口待办晨报',
 (
 ('接入什么','先接你授权的货运台账和业务邮箱。码头数据不可直连时，保留人工查询和记录来源的步骤。'),
 ('交付什么','配置好的助手、晨报样式和负责人工作台。按约定发到 Outlook 或 Teams，能追查原始依据、报告版本和投递结果。'),
 ('怎样算做成','用约定的样票验证归票、日期冲突、证据缺失和投递失败；不把未知写成已确认，不代放货或改单。'),
 ),
 '查看晨报 PDF 样例','公开演示使用合成数据。系统连接、运行时间和权限在合作前确认。',
 '提交类似需求' if ENABLED else '讨论你的进口晨报流程',
),
'en': (
 'Freight Morning Brief Automation',
 'Get import follow-ups in one brief, delivered where your team already works.',
 'Stop reconciling shipment records, change emails and last free days by hand. We configure a freight assistant that shows which shipments and containers need attention, what supports each finding and who should take over.',
 'Start with one workflow: the import morning brief',
 (
 ('Connect approved sources','Start with the freight records and operations inbox you authorize. Where terminal information needs a manual check, preserve that step and its evidence.'),
 ('Get a brief and a workbench','Receive a configured assistant, brief template and lead’s workbench. Deliver through the agreed Outlook or Teams channel and track the underlying evidence, report versions and delivery results.'),
 ('Agree how to verify it','Use agreed sample shipments to test matching, conflicting dates, missing evidence and delivery failures. The assistant does not release cargo or edit shipment records in this workflow.'),
 ),
 'View a sample morning brief (PDF)','This public demo uses synthetic data. We confirm integrations, schedules and permissions before setup.',
 'Submit a similar request' if ENABLED else 'Discuss your import brief',
)
}

def add_freight(pages,lang):
    title,hero,lead,phase,blocks,sample,note,cta=PAGES[lang]
    base='/en/' if lang=='en' else '/'
    brief='/assets/sample-brief.pdf' if lang=='en' else '/assets/sample-brief-zh.pdf'
    cards=''.join(f'<li><h3>{escape(a)}</h3><p>{escape(b)}</p></li>' for a,b in blocks)
    pages['freight-assistant']=(title,f'''<div class="hl-solutions">
      <section class="hl-solutions-hero"><div class="wrap hl-hero-copy">
      <p class="hl-kicker">{escape(title)}</p><h1>{escape(hero)}</h1><p class="hl-intro">{escape(lead)}</p>
      <div class="hl-actions"><a class="hl-action hl-action--primary" href="{base}contact/">{escape(cta)}</a>
      <a class="hl-action hl-action--secondary" href="{brief}">{escape(sample)}</a></div>
      </div></section>
      <section class="wrap hl-showcases"><h2>{escape(phase)}</h2>
      <ol class="hl-run-steps hl-freight-page-cards">{cards}</ol><p>{escape(note)}</p>
      {walkthrough(lang)}
      <div class="hl-actions"><a class="hl-action hl-action--primary" href="{base}contact/">{escape(cta)}</a></div></section></div>''')
