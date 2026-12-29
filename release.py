"""Production metadata and safe static-page behavior, shared by all builds."""
from html import escape
import os
from intake import ENABLED as INTAKE_ENABLED
from freight_page import STANDARD_PRICE
from freight_guides import GUIDES
import lfd_checker
import freight_triage
import morning_brief
from services import TITLES as SERVICE_TITLES, DESCRIPTIONS as SERVICE_DESCRIPTIONS
ORIGIN='https://harnessloop.ai'
# Vercel context is authoritative: a Preview must never inherit a production override.
PRODUCTION=(os.environ.get('VERCEL_ENV')=='production') if 'VERCEL_ENV' in os.environ else os.environ.get('SITE_ENV')=='production'
DESCRIPTIONS={
 **SERVICE_DESCRIPTIONS,
 morning_brief.SLUG: morning_brief.DESCRIPTION,
 freight_triage.SLUG: freight_triage.DESCRIPTION,
 lfd_checker.SLUG: lfd_checker.DESCRIPTION,
 '':['哈洛智能以 FDE 方法构建和持续改进企业专属 AI Harness。工作流自动化、智能体评测与可靠性改造，先诊断、验证，再部署。','HarnessLoop builds and improves custom AI agent harnesses across industries. Scope a workflow, verify a pilot, then deploy with evidence, evaluation and human approval.'],
 'how-it-works':['了解 AI 助手如何按授权使用工具、引用来源和请求复核，以及为什么每次改动都要经过独立测试和人工批准。','Learn how an AI assistant uses approved tools, records evidence and asks for review. See why changes are tested separately before release.'],
 'data-factory':['采购单上的“15 个工作日”被读成了“15 天”。切换提取、检查和修正三个步骤，看助手如何根据原文发现错误。','See why a purchase order due in 15 business days was read as 15 days. Try the extraction, evidence check and correction steps in this interactive example.'],
 'demo':['用合成晨报找出待跟进的货物，编辑或审批回信，再查看复核记录。所有操作仅在当前页面生效。','Find the shipment that needs attention, review its draft reply and inspect the review history. This synthetic demo runs in your browser.'],
 'solutions':['了解企业 AI 助手如何对接系统、设置人工复核并通过样例验收。货代与医学文献是两种应用示例。','See how HarnessLoop scopes, integrates, tests, and deploys a custom AI assistant. Freight and medical literature illustrate two different workflows.'],
 'freight-assistant':[f'货代智能助手逐柜核对邮件和台账，标出免堆截止冲突与放行状态。进口晨报标准版一次性 {STANDARD_PRICE}，含一台电脑的安装、培训与五个工作日的并行核对。',f'Match freight emails to shipment records and flag conflicting deadlines by container. The {STANDARD_PRICE} import brief includes setup on one workstation and training.'],
 'freight-email-automation':['用三封模拟 Outlook 邮件练习货代归票，核对订舱号、提单号与柜号，处理一票多柜和缺少编号的来信。免费下载进口晨报 CSV 模板。','Try three sample Outlook emails against a freight ledger. Match shipments, handle missing references and download an import morning brief CSV template.'],
 'shipment-exception-management':['一票两柜，只有一柜延长免堆期，能派车吗？对照码头通知、船司放行和提柜预约，下载逐柜跟进的晨报模板。','One bill of lading, two containers and one extension. Compare Last Free Day changes, carrier holds and pickup appointments with a free CSV template.'],
 'research':['如何判断 AI 助手有没有进步？阅读 HarnessLoop 关于版本管理、错误定位和独立测试的设计笔记，以及货代邮件和异常跟进指南。','Read HarnessLoop field notes on testing AI assistants, diagnosing errors and approving changes. Explore practical guides to freight email and exception handling.'],
 'contact':['联系 HarnessLoop，讨论业务任务与验收标准。使用本地简报工具整理需求，再由你选择是否发送邮件。','Discuss your business task and acceptance criteria with HarnessLoop. Prepare a brief locally and choose whether to email it.'],
 'faq':['企业 AI 助手怎么收费，需要哪些设备，数据是否传到外部？查看进口晨报标准版的价格、交付时间、人工审批和支持方式。','Find answers about custom AI assistant pricing, installation, data access and human review, including what the import morning brief package covers.'],
 'privacy':['了解 HarnessLoop 如何统计网站访问，以及如何处理本地简报、托管日志、视频播放请求和联系邮件。','Learn how HarnessLoop measures website visits and handles local drafts, hosting logs, video playback and email enquiries.']}
# Search-result titles, [Chinese, English]. They name the page's subject, not only its nav label.
TITLES={
 **SERVICE_TITLES,
 morning_brief.SLUG: morning_brief.TITLE,
 freight_triage.SLUG: freight_triage.TITLE,
 lfd_checker.SLUG: lfd_checker.TITLE,
 '':['企业 AI 助手定制与 Harness 工程','Custom AI Assistants & Agent Harness Engineering'],
 'demo':['货代交互演示：晨报、回复草稿与复核记录','Interactive Freight Demo – Review a Draft Reply'],
 'solutions':['企业 AI 助手如何落地：对接、验证与部署','How We Build and Deploy Custom AI Assistants'],
 'how-it-works':['AI 助手的工作原理与人工审批','How AI Assistants Work and Who Approves Changes'],
 'data-factory':['采购单数据提取与原文核对演示','Purchase Order Data Extraction Demo'],
 'freight-assistant':['货代智能助手与进口异常跟进','AI Logistics Operations Assistant for Freight Forwarders'],
 'freight-email-automation':['货代邮件自动化：三封 Outlook 邮件归票练习','Freight Forwarding Email Automation with Outlook'],
 'shipment-exception-management':['海运异常跟进：免堆截止（LFD）与放行核对','Shipment Exception Management: Last Free Day (LFD) Conflicts'],
 'research':['AI 助手评测与改进实践笔记','Field Notes on Testing AI Assistants'],
 'contact':['联系合作，讨论企业 AI 助手需求','Contact Us About a Custom AI Assistant'],
 'privacy':['隐私说明','Privacy Notice'],
 'faq':['常见问题：本地运行、收费与交付','AI Assistant FAQ – Pricing, Setup and Data Access']}
def privacy(en):
 if en:return '''<div class="wrap subhero"><span class="eyebrow">PRIVACY</span><h1>How we handle your information</h1><p class="micro">Updated 29 December 2026</p><h2>What this website does</h2><p class="lead">HarnessLoop is an informational website with synthetic demonstrations. It has no user accounts, payment processing or file uploads. Service scope and data handling for a client project are agreed separately before any project data is provided.</p><h2>A brief stays in your browser</h2><p>The brief tool generates text in the current page. It does not submit your input to a server, save it in cookies or local storage, or retain it after refresh or a language switch. Copying uses your browser clipboard. The email link opens your mail application with a draft; you decide whether to send it.</p>
<h2>Freight morning brief</h2><p>File reading, matching and report generation happen locally. When you choose to continue from another tool, that tab passes your inputs directly to the new brief tab on this site. We do not receive the contents. Copies and exports contain shipment references, owners and notes. Protect those files. Outside the demo, we count the first report, first report with both email and ledger data, first manual link, first successful copy and first Excel download click per page load. We do not include your entries or results.</p><h2>Freight email triage</h2><p>Classification and matching run in this browser. We do not upload or store messages, shipment references or ledger entries. A downloaded CSV or copied text can contain shipment IDs. Clear the page when finished. We count the first successful analysis and the first successful copy or CSV export click per page load, excluding examples. No entered text, categories, results or IDs are included in analytics.</p><h2>Container checker</h2><p>Checks run in your browser. Entries and results are not sent to our servers. You can copy or save text to your device. We count the first successful copy of a non-example check per page load without recording its contents.</p><h2>Website analytics</h2><p>We use Vercel Web Analytics on our public site to count visitors and page views. Reports can include the referring site, approximate location, browser and device type. We count completed demo reviews and email matching exercises, plus clicks on CSV templates, sample PDFs, setup assessments, workflow diagnosis and email links. An email click does not confirm that a message was sent. Where the inquiry form is enabled, we count only a confirmed, successful receipt as an inquiry event; no receipt identifier or form contents are included.</p><p>We report the public page path and only predefined campaign codes for source, medium and campaign. For ChatGPT, we normalize its known source code or an exact HTTPS referring hostname to the fixed code chatgpt; no external referrer path or conversation reference is included in the custom attribution. We exclude other query parameters and page fragments. The current tab can temporarily store those codes and an expiry time in session storage to attribute actions for up to 30 minutes. We do not send your answers, scores, review decision, draft text, contact details or form entries to Web Analytics. These statistics do not require tracking cookies. See <a href="https://vercel.com/docs/analytics/privacy-policy" rel="noopener noreferrer" target="_blank">how Vercel measures visits</a>.</p>
<h2>Language and hosting</h2><p>Chinese and English pages have separate addresses. You can switch languages in the header without storing a preference in cookies or local storage. We use no advertising scripts or external fonts. Our hosting provider may process network and request information to serve and secure the website. See <a href="https://vercel.com/legal/privacy-policy" rel="noopener noreferrer" target="_blank">Vercel’s privacy notice</a>.</p>
<h2>The demo video</h2><p>The home page loads the cover image from this site. When you play the video or follow the GitHub link, your browser connects to GitHub, which receives your IP address as part of the request.</p><h2>When you email</h2><p>Messages you choose to send to contact@harnessloop.ai pass through email providers and are available to the recipient to review and respond to your enquiry. Email is separate from the local brief tool. Please do not send medical records, personal sensitive information, credentials or confidential client data. Agree a suitable data-sharing process before supplying project materials.</p><h2>Questions and requests</h2><p>For questions about this website or information you have sent, contact <a href="mailto:contact@harnessloop.ai">contact@harnessloop.ai</a>. Include only the information needed to identify your enquiry.</p></div>'''
 return '''<div class="wrap subhero"><span class="eyebrow">隐私说明</span><h1>我们如何处理你的信息</h1><p class="micro">更新于 2026 年 12 月 29 日</p><h2>本站的范围</h2><p class="lead">HarnessLoop 是业务介绍与合成演示网站，不提供用户账号、支付或文件上传。客户项目的服务范围与数据处理方式，应在提供项目数据前另行约定。</p><h2>简报只在浏览器中生成</h2><p>简报工具在当前页面中生成文字，不向服务器提交输入，不写入 Cookie 或本地存储，刷新或切换语言后不保留。复制功能使用浏览器剪贴板。邮件链接会在邮件客户端中打开草稿，是否发送由你决定。</p>
<h2>货代异常晨报</h2><p>读取文件、归票和生成晨报均在本地完成。你主动选择带入晨报时，原工具会把输入直接传给本站新开的晨报标签页，网站服务器不会收到内容。请妥善保管含货运编号、负责人和备注的复制文本与导出文件。每次打开页面只统计首次生成、首次同时使用邮件和台账、首次人工归票、首次成功复制和首次点击下载 Excel，排除示例，不上传输入内容或结果。</p><h2>货代邮件分类与归票</h2><p>分类和归票仅在浏览器内运行。网站不会上传或存储邮件、编号和台账。复制的文本或下载的 CSV 可能包含货运编号，用完请清空页面。每次加载后分别统计首次成功分析和首次成功复制或点击导出，示例操作除外。统计中不含输入、类别、结果或编号。</p><h2>集装箱核对工具</h2><p>核对在浏览器中完成，输入和结果不会发到我们的服务器。你可以自行复制或保存文本。每次加载页面后，仅统计首次成功复制非示例结果的操作，不记录内容。</p><h2>网站访问统计</h2><p>我们在正式网站使用 Vercel Web Analytics 统计访客数和页面浏览量。报表中可能包含来源网站、大致地区、浏览器和设备类型。我们还统计演示复核和邮件归票练习的完成次数，以及 CSV 模板、晨报样例、安装评估、业务流程诊断和邮件链接的点击次数。点击邮件链接不代表邮件已经发送。站内需求表单启用时，仅在确认成功收到提交后计一次咨询事件，统计不含收件编号或表单内容。</p><p>统计时仅保留公开页面路径及预设的推广来源、媒介和活动代码，过滤其他查询参数和页内定位信息。对于 ChatGPT，将已知来源代码或精确匹配的 HTTPS 来源域名归一为固定代码 chatgpt，归因不包含来源页面路径或对话编号。当前标签页可通过会话存储暂存这些代码和过期时间，用于关联 30 分钟内的操作。我们不会将答题选择、分数、复核选择、草稿或简报内容、联系方式和表单输入发送给统计服务。访问统计不使用追踪 Cookie。详见 <a href="https://vercel.com/docs/analytics/privacy-policy" rel="noopener noreferrer" target="_blank">Vercel 的访问统计说明</a>。</p>
<h2>语言选择与网站托管</h2><p>中英文页面各有固定网址，通过页首链接切换语言，无需在 Cookie 或本地存储中保存语言偏好。本站不使用广告脚本或外部字体。托管服务商可能为提供网站和保障安全处理网络及访问请求信息，详见 <a href="https://vercel.com/legal/privacy-policy" rel="noopener noreferrer" target="_blank">Vercel 隐私说明</a>。</p>
<h2>关于演示视频</h2><p>首页只从本站加载视频封面。点击播放或打开下方的 GitHub 链接时，浏览器会向 GitHub 发起请求，GitHub 会接收到你的 IP 地址。</p><h2>当你主动发送邮件</h2><p>主动发送到 contact@harnessloop.ai 的邮件会经过邮件服务商处理，收件方可阅读并用于了解和回复你的咨询。这与本地简报工具是不同的处理过程。请勿发送病历、个人敏感信息、密码或客户机密；提供项目资料前，请先约定适当的数据交换方式。</p><h2>问题与请求</h2><p>如对本站或已发送的信息有疑问，请联系 <a href="mailto:contact@harnessloop.ai">contact@harnessloop.ai</a>，仅提供定位咨询所需的信息。</p></div>'''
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
  intro_start=body.index('<div class="box"><h3>')
  form_start=body.index('<form class="form" id="brief-form">',intro_start)
  body=body[:intro_start]+f'<div class="box"><p class="brief-intro">{limit}</p>'+body[form_start:]
  body=body.replace('<form class="form" id="brief-form">','<div class="form" id="brief-form" hidden role="group" aria-label="'+('Local brief tool' if en else '本地简报工具')+'">').replace('</form>','</div>')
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
 share=f"{ORIGIN}/assets/share/{slug or 'home'}-{lang}.jpg"
 alt=escape('HarnessLoop · '+title)
 kind='article' if slug in GUIDES else 'website'
 from seo import structured
 return desc, structured(lang,slug,title,desc,share)+f'''<link rel="canonical" href="{url}"><link rel="alternate" hreflang="zh-CN" href="{zh}"><link rel="alternate" hreflang="en" href="{en}"><link rel="alternate" hreflang="x-default" href="{en}"><meta property="og:type" content="{kind}"><meta property="og:site_name" content="HarnessLoop"><meta property="og:title" content="{escape(title)} | HarnessLoop"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="{'en_US' if lang=='en' else 'zh_CN'}"><meta property="og:image" content="{share}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{alt}"><meta name="twitter:image" content="{share}"><meta name="twitter:image:alt" content="{alt}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(title)} | HarnessLoop"><meta name="twitter:description" content="{escape(desc)}">'''
