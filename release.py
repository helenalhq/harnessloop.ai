"""Production metadata and safe static-page behavior, shared by all builds."""
from html import escape
import os
from intake import ENABLED as INTAKE_ENABLED
ORIGIN='https://harnessloop.ai'
# Vercel context is authoritative: a Preview must never inherit a production override.
PRODUCTION=(os.environ.get('VERCEL_ENV')=='production') if 'VERCEL_ENV' in os.environ else os.environ.get('SITE_ENV')=='production'
DESCRIPTIONS={
 '':['HarnessLoop 为你的业务接通授权系统、跑通流程、交付在指定设备运行的 AI 助手，并把反馈变成经过验证的版本改进。','HarnessLoop connects approved systems, builds AI assistants that run your workflows, and turns team feedback into tested improvements you control.'],
 'how-it-works':['了解 HarnessLoop 的运行环与改进环：明确权限、保留证据、验证候选版本，再决定发布。','Explore execution and improvement loops: scoped permissions, traceable evidence, independent validation and controlled releases.'],
 'data-factory':['通过合成采购示例，了解资料抽取、来源定位、质量检查和候选改进如何组成数据与知识工厂。','A synthetic procurement example shows how extraction, source evidence, quality checks and candidate improvements form a data factory.'],
 'demo':['三幕交互演示：合成晨报汇总异常、跟进卡审批草稿、四元组留痕记录。只读、无后端、不收集数据。','A three-act interactive demo: a synthetic morning brief, an approval card and a four-part audit trail. Read-only, no backend, no data collection.'],
 'solutions':['了解货代智能助手的进口晨报、异常交接流程，以及医学文献及情报管理助手的证据跟踪与简报。','Explore the freight assistant’s import morning brief workflow and the medical literature assistant’s evidence tracking and research briefs.'],
 'freight-assistant':['哈洛智能为国际货代团队提供 AI 智能助手。连接已授权的货运台账和业务邮箱，按票归集邮件、提示异常与待核对事项。进口流程标准版 US$2,500。','AI assistant for freight forwarders. Match shipment emails to records, flag exceptions, and prepare handoffs. One import workflow installed for US$2,500.'],
 'freight-email-automation':['货代邮件怎么归票？用 Outlook 邮件和货运台账核对票号、提单号与箱号，保留邮件来源，歧义交人工。','A freight email automation checklist: match Outlook messages to shipment, bill of lading and container IDs while keeping uncertain matches for review.'],
 'shipment-exception-management':['货代异常跟进指南：台账和邮件的免堆截止不同，先核对同柜同节点，再保留两条证据、派给负责人。','A shipment exception management checklist for conflicting last free dates: retain both sources, confirm the deadline type, and assign the verification.'],
 'research':['HarnessLoop 实践笔记：双闭环设计、失败分类、独立评测与可追溯的版本改进。','HarnessLoop design notes on dual loops, failure classification, independent evaluation and traceable version improvement.'],
 'contact':['联系 HarnessLoop，讨论业务任务与验收标准。使用本地简报工具整理需求，再由你选择是否发送邮件。','Discuss your business task and acceptance criteria with HarnessLoop. Prepare a brief locally and choose whether to email it.'],
 'faq':['关于本地运行、数据边界、申报合规、收费与交付的常见问题。','Local operation, data boundaries, filing compliance, pricing and delivery: questions and answers.'],
 'privacy':['了解 HarnessLoop 网站的本地简报、语言偏好、托管访问日志与邮件联系的数据处理范围。','Learn about local briefs, language preferences, hosting access logs and email contact on the HarnessLoop website.']}
# Search-result titles, [Chinese, English]. They name the page's subject, not only its nav label.
TITLES={
 '':['企业 AI 智能助手定制与工作流自动化','Custom AI Assistant Development & Workflow Automation'],
 'demo':['交互演示：晨报、审批与留痕','Interactive Demo: Brief, Approval, Audit Trail'],
 'solutions':['货代与医学文献 AI 助手示例','Examples: Freight & Medical AI Assistants'],
 'how-it-works':['工作原理：运行环与改进环','How It Works: Run Loop and Improvement Loop'],
 'data-factory':['数据与知识工厂：合成示例演示','Data & Knowledge Factory: Synthetic Demo'],
 'freight-assistant':['货代智能助手｜国际货代工作流自动化','AI Assistant for Freight Forwarders'],
 'freight-email-automation':['货代邮件自动化：Outlook 邮件归票','Freight Email Automation: Match Outlook to Shipments'],
 'shipment-exception-management':['货代异常跟进：免堆截止冲突','Shipment Exception Management: Last Free Date Conflicts'],
 'research':['实践笔记：设计方法与证据','Field Notes: Design Methods and Evidence'],
 'contact':['联系合作','Contact HarnessLoop'],
 'privacy':['隐私说明','Privacy Notice'],
 'faq':['常见问题：本地运行、收费与交付','FAQ: Local Operation, Pricing and Delivery']}
def privacy(en):
 if en:return '''<div class="wrap subhero"><span class="eyebrow">PRIVACY</span><h1>Your information, in context.</h1><p class="micro">Updated 15 November 2026</p><h2>What this website does</h2><p class="lead">HarnessLoop is an informational website with synthetic demonstrations. It has no user accounts, payment processing or file uploads. Service scope and data handling for a client project are agreed separately before any project data is provided.</p><h2>A brief stays in your browser</h2><p>The brief tool generates text in the current page. It does not submit your input to a server, save it in cookies or local storage, or retain it after refresh or a language switch. Copying uses your browser clipboard. The email link opens your mail application with a draft; you decide whether to send it.</p><h2>Local storage and hosting</h2><p>This website stores nothing in your browser: no cookies and no local storage. Chinese and English pages have stable URLs; use the language link in the header to switch, and in-site links keep your language. This website does not include analytics trackers, advertising scripts, third-party fonts or an external form service. Hosting providers may process network and request information to serve and secure the website. For Vercel’s practices, see <a href="https://vercel.com/legal/privacy-policy" rel="noopener noreferrer" target="_blank">Vercel’s privacy notice</a>.</p><h2>The demo video</h2><p>The walkthrough video on the home page is hosted on GitHub (github.com), not on this website. The still image and player appear first; the video itself is requested from GitHub only when you press play, and GitHub then receives your IP address for that request. A link under the video opens the same file on GitHub.</p><h2>When you email</h2><p>Messages you choose to send to contact@harnessloop.ai pass through email providers and are available to the recipient to review and respond to your enquiry. Email is separate from the local brief tool. Please do not send medical records, personal sensitive information, credentials or confidential client data. Agree a suitable data-sharing process before supplying project materials.</p><h2>Questions and requests</h2><p>For questions about this website or information you have sent, contact <a href="mailto:contact@harnessloop.ai">contact@harnessloop.ai</a>. Include only the information needed to identify your enquiry.</p></div>'''
 return '''<div class="wrap subhero"><span class="eyebrow">隐私说明</span><h1>清楚说明，<br>信息在哪里处理。</h1><p class="micro">更新于 2026 年 11 月 15 日</p><h2>本站的范围</h2><p class="lead">HarnessLoop 是业务介绍与合成演示网站，不提供用户账号、支付或文件上传。客户项目的服务范围与数据处理方式，应在提供项目数据前另行约定。</p><h2>简报只在浏览器中生成</h2><p>简报工具在当前页面中生成文字，不向服务器提交输入，不写入 Cookie 或本地存储，刷新或切换语言后不保留。复制功能使用浏览器剪贴板。邮件链接会在邮件客户端中打开草稿，是否发送由你决定。</p><h2>本地存储与托管</h2><p>本站不在你的浏览器中保存任何数据：没有 Cookie，也没有本地存储。中英文页面各有固定网址，通过页首语言链接切换，站内链接会保持你的语言。本站没有接入分析追踪、广告脚本、第三方字体或外部表单服务。托管服务商可能为提供网站和保障安全处理网络及访问请求信息。Vercel 的处理方式见其<a href="https://vercel.com/legal/privacy-policy" rel="noopener noreferrer" target="_blank">隐私说明</a>。</p><h2>关于演示视频</h2><p>首页的演示视频托管在 GitHub（github.com），不在本站服务器上。页面先显示封面图和播放器，只有在你点击播放时才会向 GitHub 请求视频，届时 GitHub 会收到你的 IP 地址。视频下方的链接可在 GitHub 上打开同一文件。</p><h2>当你主动发送邮件</h2><p>主动发送到 contact@harnessloop.ai 的邮件会经过邮件服务商处理，收件方可阅读并用于了解和回复你的咨询。这与本地简报工具是不同的处理过程。请勿发送病历、个人敏感信息、密码或客户机密；提供项目资料前，请先约定适当的数据交换方式。</p><h2>问题与请求</h2><p>如对本站或已发送的信息有疑问，请联系 <a href="mailto:contact@harnessloop.ai">contact@harnessloop.ai</a>，仅提供定位咨询所需的信息。</p></div>'''
def prepare(body,slug,en):
 if slug=='privacy':
  doc=privacy(en)
  if INTAKE_ENABLED:
   addition=('<h2>Project inquiries</h2><p>When you submit the separate inquiry form, we store the reply email and details you provide in a restricted system for reviewing and responding to your request. Do not provide confidential or sensitive details. To ask about or delete a request, contact us through the address below and include your receipt reference if available.</p>' if en else '<h2>站内项目需求</h2><p>通过独立的站内表单提交时，你提供的回复邮箱和需求信息会存入受限系统，用于处理和回复咨询。请勿提供机密或敏感信息。如需查询或删除需求，可通过下方邮箱联系，并在可能时附上收件编号。</p>')
   doc=doc.replace('</div>',addition+'</div>',1)
  return doc
 body=body.replace('在每次反馈中进化。','以验证驱动持续进化。')
 if slug=='contact':
  # The direct email address is primary; the optional brief never submits or sends anything.
  limit=('The local brief tool does not submit or send messages. The email link opens a draft in your mail app; you review and send it.' if en else '本地简报工具不会提交表单或自动发邮件。邮件链接只会在你的邮件客户端打开草稿，由你检查并发送。')
  explanation=f'<strong>{"Your email stays under your control" if en else "邮件由你检查并发送"}</strong><span class="notice-note">{limit}</span>'
  body=body.replace('<div class="box"><h3>', '<div class="box"><div class="notice notice-steps">'+explanation+'</div><h3>',1)
  body=body.replace('<form class="form" id="brief-form">','<div class="form" id="brief-form" role="group" aria-label="'+('Local brief tool' if en else '本地简报工具')+'">').replace('</form>','</div>')
  body=body.replace('type="submit"','type="button" id="generate-brief"')
  body=body.replace('name="task"','name="task" autocomplete="off"').replace('name="pain"','name="pain" autocomplete="off"').replace('name="criteria"','name="criteria" autocomplete="off"')
  body+='<noscript><p class="wrap notice">'+('JavaScript is unavailable. The brief tool is disabled; use the email address above to contact us. Nothing entered here is submitted.' if en else 'JavaScript 不可用，简报工具无法运行。请使用上方邮箱联系；这里填写的内容不会提交。')+'</p></noscript>'
 if slug=='data-factory':
  body+='<noscript><p class="wrap notice">'+('Static example: the source says “15 business days”, but the baseline extracts “15 days”. A candidate keeps the original unit; independent validation is still required.' if en else '静态示例：原文为“15 个工作日”，基线误提取为“15 天”。候选版本保留原始单位，但仍需独立验证。')+'</p></noscript>'
 return body

def metadata(lang,slug,title):
 path='/zh/' if lang=='zh' and not slug else ('/en/' if lang=='en' else '/')+(slug+'/' if slug else '')
 zh=ORIGIN+'/'+(slug+'/' if slug else 'zh/');en=ORIGIN+'/en/'+(slug+'/' if slug else '')
 desc=DESCRIPTIONS[slug][lang=='en'];url=ORIGIN+path
 share=ORIGIN+('/assets/social-zh.png' if lang=='zh' else '/assets/social.png');alt='HarnessLoop：企业 AI 智能助手定制与工作流自动化' if lang=='zh' else 'HarnessLoop: an AI assistant of your own, built around your work'
 from seo import structured
 return desc, structured(lang,slug,title,desc)+f'''<link rel="canonical" href="{url}"><link rel="alternate" hreflang="zh-CN" href="{zh}"><link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="x-default" href="{en}"><meta property="og:type" content="website"><meta property="og:site_name" content="HarnessLoop"><meta property="og:title" content="{escape(title)} | HarnessLoop"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="{'en_US' if lang=='en' else 'zh_CN'}"><meta property="og:image" content="{share}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{alt}"><meta name="twitter:image" content="{share}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(title)} | HarnessLoop"><meta name="twitter:description" content="{escape(desc)}">'''
