"""Visible, bilingual answers and matching machine-readable entities."""
import json
from html import escape
from freight_page import STANDARD_PRICE
ORIGIN='https://harnessloop.ai'
FAQ={
'zh':[
('这个助手装在哪里运行？','安装在你自己选定的电脑或工作站上，本地台账保留在你指定的环境；如使用云模型或外部渠道，哪些信息可以传出须事先约定。需要我方远程支持时，先经你临时授权，操作记录保留。'),
('AI 会不会自己发邮件、自己改单？','不会。对外动作默认只生成草稿，经你审批后才执行。不确定的信息会被标出，不会被猜成答案。'),
('用哪个模型？账号由谁提供？','我们与主流桌面 Agent 运行时配合使用，模型账号由你自备，用量与费用你自己可见、可控。'),
('ISF 与报关由你们代申报吗？','不代申报。ISF 与报关须经持牌报关行和 ABI/ACE 通道（美国海关与边境保护局要求）。我们做草拟、核对与期限看护。'),
('需要什么设备？','一台普通办公电脑或工作站即可，不需要服务器机房。具体配置在评估任务后确认。'),
('怎么收费？',f'进口货代晨报标准版一次性交付价为 {STANDARD_PRICE}，覆盖一处办公室的一台工作电脑。其他工作流程按任务和验收范围单独报价。我们提供年度维保，不按席位收费。'),
('出错了怎么办？','每台部署保留运行日志与复核记录，问题优先修复；支持方式与响应约定在合作时写入范围。'),
('和 SaaS 工具有什么不同？','运行位置由你选择，流程按你的作业规范配置。外部系统、数据权限和需要人确认的步骤先约定清楚。'),
('多长时间能上线？','约定样本验证通过后，部署通常两周内完成（不含影子运行期）。具体时间以任务评估为准。'),
('你们是谁？','HarnessLoop 以单人公司（OPC）的方式运作，你直接与运营它的人沟通。我们建议从一个具体任务开始合作：contact@harnessloop.ai。')],
'en':[
('Where does the assistant run?','On a computer or workstation you choose. Local run records stay in the environment you choose. Agree on what may be sent to any cloud model or external channel before setup. Remote support, if needed, happens only with your temporary authorization and is logged.'),
('Will the AI send emails or change documents on its own?','No. External actions start as drafts and only go out after your approval. Missing or uncertain information is flagged, never guessed.'),
('Which model do you use, and whose account?','We work with mainstream desktop agent runtimes. You bring your own model account, so usage and cost stay visible and under your control.'),
('Do you file ISF or customs entries for us?','No. ISF and entry filing must go through licensed customs brokers and ABI/ACE (per U.S. CBP). We draft, check and watch deadlines.'),
('What hardware do we need?','An ordinary office computer or workstation. No server room required. Exact requirements follow the task assessment.'),
('How does pricing work?',f'The standard import freight morning brief costs {STANDARD_PRICE} for setup on one computer in one office. We quote other workflows after agreeing on the task and acceptance criteria. We offer annual maintenance, with no per-seat subscription.'),
('What happens when something goes wrong?','Every deployment keeps run logs and review records, and issues are fixed as a priority. Support terms are agreed in scope.'),
('How is this different from SaaS tools?','The workflow follows your operating procedures and runs in an environment you choose. Integrations, data permissions and human review are agreed up front.'),
('How long does it take to go live?','After agreed sample verification, deployment typically takes about two weeks, excluding a shadow-running period. Final timing depends on the task assessment.'),
('Who are you?','HarnessLoop is run as a one-person company (OPC), so you work directly with the person who runs it. We suggest starting with one concrete task: contact@harnessloop.ai.')]
}
def extend(pages,lang):
 en=lang=='en'
 title='Frequently asked questions' if en else '常见问题'
 body='<div class="wrap subhero"><span class="eyebrow">'+('Working with HarnessLoop' if en else '合作指南')+'</span><h1>'+title+'</h1><p class="lead">'+('Learn where the assistant runs, who reviews its work and what to expect from setup and pricing.' if en else '了解助手在哪里运行、谁来复核结果，以及部署和收费如何安排。')+'</p></div><section class="wrap hl-faq-list">'
 for i,(q,a) in enumerate(FAQ[lang]):
  opened=' open' if i==0 else ''
  body+=f'<details class="faq-question"{opened}><summary>{escape(q)}</summary><p>{escape(a)}</p></details>'
 base='/en/' if en else '/'
 body+='<p class="hl-faq-more"><a href="'+base+'how-it-works/">'+('See how it works' if en else '了解工作原理')+'</a> · <a href="'+base+'data-factory/">'+('See the synthetic data-factory demonstration' if en else '查看数据工厂合成演示')+'</a></p></section>'
 pages['faq']=(title,body)
 title,body=pages[''];pages['']=(('An AI Assistant of Your Own, Built Around Your Work' if en else '按你的业务定制的私有 AI 助手'),body)
 title,body=pages['how-it-works'];pages['how-it-works']=(('How an AI Agent Harness Works' if en else 'AI Agent Harness 工作原理与双闭环'),body)

def structured(lang,slug,title,desc):
 base='/en/' if lang=='en' else '/';url=ORIGIN+('/zh/' if lang=='zh' and not slug else base+(slug+'/' if slug else ''))
 org={'@type':'Organization','@id':ORIGIN+'/#organization','name':'HarnessLoop','url':ORIGIN,'email':'contact@harnessloop.ai'}
 web={'@type':'WebSite','@id':ORIGIN+'/#website','url':ORIGIN,'name':'HarnessLoop','publisher':{'@id':org['@id']},'inLanguage':['zh-CN','en']}
 page={'@type':'FAQPage' if slug=='faq' else 'WebPage','@id':url+'#webpage','url':url,'name':title+' | HarnessLoop','description':desc,'inLanguage':'en' if lang=='en' else 'zh-CN','isPartOf':{'@id':web['@id']},'about':{'@id':org['@id']}}
 if slug=='freight-assistant':
  from freight_page import PAGES
  page['mainEntity']={'@type':'Service','@id':url+'#service','url':url,'name':PAGES[lang]['title'],
    'description':desc,'provider':{'@id':org['@id']},
    'offers':{'@type':'Offer','price':2500,'priceCurrency':'USD','url':url+'#freight-plan',
      'name':'Import Morning Brief Standard' if lang=='en' else '进口晨报标准版'}}
 if slug=='faq':page['mainEntity']=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in FAQ[lang]]
 return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':[org,web,page]},ensure_ascii=False).replace('<','\\u003c')+'</script>'
