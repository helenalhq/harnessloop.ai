from pathlib import Path
from html import escape
from release import PRODUCTION, ORIGIN, TITLES, metadata, prepare
from intake import ENABLED as INTAKE_ENABLED
root=Path(__file__).parent/'dist'
analytics_script='<script defer src="/assets/analytics.js"></script>' if PRODUCTION else ''
nav=[('services','服务'),('demo','交互演示'),('solutions','业务示例'),('how-it-works','工作原理'),('faq','常见问题')]
def cta():return '''<div class="wrap band"><div><h2>你希望助手接手哪一步？</h2><p class="lead">告诉我们目前最费时的环节，以及谁来复核结果。</p></div><a class="btn" href="/contact/">讨论你的工作流程 <span>↗</span></a></div>'''
pages={}
pages['how-it-works']=('工作原理','''<section class="light"><div class="wrap"><span class="eyebrow">系统的组成</span><h2>为业务补齐四个层次。</h2><div class="sysgrid"><div><h3>模型 · 推理能力</h3><p>选择与任务匹配的模型与推理预算。</p></div><div><h3>信息与工具 · 任务资源</h3><p>授权资料、来源证据与可用工具。</p></div><div><h3>流程与权限 · 执行边界</h3><p>执行步骤、权限范围与人工节点。</p></div><div><h3>评测与反馈 · 改进依据</h3><p>验收标准、失败分类与回归检查。</p></div></div><p class="lead">这是一种系统设计方法，不意味着所有业务都能自动优化，也不等于持续训练模型权重。</p><p class="hl-approach-links"><a href="/data-factory/">查看数据工厂合成演示 →</a><a href="/research/">阅读实践笔记 →</a></p></div></section><section class="wrap"><span class="eyebrow">试点交付方向</span><h2>可交付的，不只有一次回答。</h2><div class="steps"><div class="step"><h3>业务专属 Harness</h3><p>任务定义、数据与工具接入方案、权限及人工节点。</p></div><div class="step"><h3>可执行的质量标准</h3><p>代表性样本、评测维度、失败分类与回归检查方法。</p></div><div class="step"><h3>受控的版本改进机制</h3><p>候选与基线对比、独立验证、发布边界和回退方案。</p></div><div class="step"><h3>可追溯的运行记录</h3><p>将来源、版本、执行步骤与人工决策纳入试点设计。</p></div></div><p class="notice">以上是服务设计与试点交付方向。具体能力、接入方式和交付范围以场景评估与合作约定为准。</p></section>''')
pages['data-factory']=('数据与知识工厂','''<div class="wrap subhero"><span class="eyebrow">数据与知识工厂</span><h1>“15 个工作日”，<br>怎么变成了“15 天”？</h1><p class="lead">用一份采购单，看助手如何找到原文、发现漏掉的时间单位，并提出修正方案。</p></div><section class="wrap" style="padding-top:10px"><h2 class="example-heading">核对采购单的交货期限</h2><p class="notice">合成示例。切换下面三个步骤，比较预设结果。演示不调用模型，也不代表实际性能。</p><div class="tabs" role="tablist" aria-label="演示步骤"><button role="tab" aria-selected="true" data-stage="0"><span>01</span> 原始提取</button><button role="tab" aria-selected="false" data-stage="1"><span>02</span> 质量检查</button><button role="tab" aria-selected="false" data-stage="2"><span>03</span> 候选改进</button></div><div class="two"><div class="box"><div class="demohead"><h3>输入资料</h3><span class="tag">合成资料 001</span></div><p class="source">[L1] 项目：样例设备采购<br>[L2] 订购数量为 20 台。<br>[L3] 单价为人民币 1,200 元，含税。<br>[L4] 交货时间为订单确认后 15 个工作日。<br>[L5] 运费由双方另行确认。</p><p class="micro">保留原文 · 对应证据</p></div><div class="box" id="demo-output" aria-live="polite"></div></div><div class="box" style="margin-top:24px"><span class="eyebrow">发布之前</span><h3>候选改进，不等于已经发布。</h3><p>该示例只展示一个已知错误如何进入改进流程。是否采用候选版本，还需要独立样本、回归检查和约定的发布决策。没有验证的数据，保持未知。</p></div></section>''')
pages['research']=('实践与研究','''<div class="wrap subhero"><span class="eyebrow">实践笔记</span><h1>怎样验证 AI 助手的改进？</h1><p class="lead">HarnessLoop 的设计笔记记录了三件事：如何隔离版本改动、定位错误，以及判断一次修正是否值得上线。以下为方法说明，不涉及客户数据。</p></div><section class="wrap" style="padding-top:10px"><article class="article" id="note-versions"><small><a href="#note-versions">笔记 01</a></small><div><h2>为什么要把运行环和改进环分开？</h2><p>完成业务任务与修改系统配置，是两种风险不同的动作。将它们分开，才能明确谁能改、改什么、何时生效。</p><details open><summary>展开设计笔记</summary><p>运行环使用固定版本执行任务；改进环收集问题并提出候选。候选必须经过独立评测和发布闸门，不能凭一次成功自动改写生产流程。发布之后仍需监测，并保留回退版本。</p></details></div><span>↗</span></article><article class="article" id="note-failures"><small><a href="#note-failures">笔记 02</a></small><div><h2>数据工厂：先建立失败分类，再谈优化</h2><p>缺失信息、错误推断、单位转换和来源丢失，需要不同的检查方法。</p><details><summary>展开设计笔记</summary><p>对每个字段分别记录来源位置、提取值和验证状态。缺失不等于否定，不确定不等于错误。先确认失败类型，再决定通过规则、上下文补充、工具调整还是人工判断解决。</p></details></div><span>↗</span></article><article class="article" id="note-evidence"><small><a href="#note-evidence">笔记 03</a></small><div><h2>从候选版本到业务证据</h2><p>优化样本上的进步，不一定能迁移到下一批数据。回归检查和独立测试同样重要。</p><details><summary>展开设计笔记</summary><p>在试点中，我们建议分离开发样本与独立评测样本，并同时关注质量、成本、时延和人工复核负担。基线、样本分布与评测边界未建立前，不报告提升百分比。</p></details></div><span>↗</span></article><div class="notice">技术参考：<a class="textlink" href="https://github.com/rsi-gear/gear" target="_blank" rel="noopener noreferrer">GEAR 开源项目 ↗</a>。引用用于说明研究方向，不代表合作、背书或已完成的产品集成。</div></section>''')
pages['contact']=('关于与合作','''<div class="wrap subhero"><span class="eyebrow">关于与合作</span><h1>先聊聊，<br>你想解决哪件具体的事。</h1><p class="lead">HarnessLoop 聚焦业务适配的 AI 执行系统。我们希望与数据和知识密集型业务一起，把一个具体任务做成可检查、可改进的工作流。</p></div><section class="wrap two" style="padding-top:10px"><div><h2>先定义一个小而清晰的试点。</h2><div class="steps"><div class="step"><h3>场景诊断</h3><p>明确任务、瓶颈与风险边界。</p></div><div class="step"><h3>样本与基线</h3><p>用获授权、脱敏的代表性样本确定验收方式。</p></div><div class="step"><h3>定制试点</h3><p>构建最小工作流，核验质量与人工成本。</p></div><div class="step"><h3>接入与持续优化</h3><p>按验证结果决定范围、发布与后续迭代。</p></div></div></div><div class="box"><h3>整理你的场景简报</h3><p>本页仅在浏览器中生成简报，不发送、不保存。正式联系入口将在确认后接入。</p><form class="form" id="brief-form"><label>希望 AI 完成什么任务？<input name="task" required maxlength="200" placeholder="例如：汇总在途货物的异常"></label><label>当前最难的部分<textarea name="pain" required maxlength="800" placeholder="例如：要在几个系统之间来回切换，重要邮件容易漏"></textarea></label><label>什么结果才算合格？<textarea name="criteria" required maxlength="800" placeholder="例如：每个结论都能指到原始邮件或系统记录"></textarea></label><label>称呼与公司（选填）<input name="name" autocomplete="off" maxlength="120" placeholder="例如：李经理 · 某某国际货运"></label><button class="btn" type="submit">生成本地简报 ↗</button></form><p class="micro">请勿填写患者信息、客户个人信息、密码或商业机密。</p><div id="brief-panel" class="hidden"><h3>简报已在本地生成，尚未发送</h3><pre class="brief" id="brief"></pre><button class="btn secondary" id="copy-brief" type="button">复制简报</button><p id="copy-status" role="status"></p></div></div></section>''')

pages['privacy']=('隐私说明','')  # Body is generated by release.privacy(); no duplicate copy here.
from en_content import pages as en_pages, cta as en_cta
from refine import enhance
enhance(pages)
enhance(en_pages, True)
from seo import extend
extend(pages,'zh')
extend(en_pages,'en')
from solutions import add_solutions
from demo import add_demo
from freight_page import add_freight
from freight_guides import GUIDE_DATE, GUIDES, add_guides, guide_links
from freight_practice import write_brief
from lfd_checker import SLUG as LFD, checker
from freight_triage import SLUG as TRIAGE, worksheet
from morning_brief import SLUG as BRIEF, worksheet as brief_page
from business import home_body, contact_body
from services import add_services, SERVICE_SLUGS, diagnosis_link
add_solutions(pages,'zh')
add_solutions(en_pages,'en')
add_demo(pages,'zh')
add_demo(en_pages,'en')
add_freight(pages,'zh')
add_freight(en_pages,'en')
add_guides(pages,'zh')
add_guides(en_pages,'en')
add_services(pages,'zh')
add_services(en_pages,'en')
# Only date substantial edits. A rebuild or a new deployment isn't a page change.
modified = {
    '': '2026-12-29', 'contact': '2026-12-29', 'freight-assistant': '2026-12-22',
    **dict.fromkeys(SERVICE_SLUGS, '2026-12-29'),
    **dict.fromkeys(GUIDES, GUIDE_DATE),
    'privacy': '2026-12-29', LFD: '2026-12-26', TRIAGE: '2026-12-26', BRIEF: '2026-12-26',
}
sitemap_entries = []
for lang, content in [('zh',pages),('en',en_pages)]:
 content[LFD] = checker(lang)
 content[TRIAGE] = worksheet(lang)
 content[BRIEF] = brief_page(lang,root/'assets')
 write_brief(root/'assets',lang)
 for slug,(title,body) in content.items():
  if not slug: body=home_body(lang)
  if slug=='research': body+=guide_links(lang)
  body=prepare(body,slug,lang=='en')
  if slug=='contact': body=contact_body(body,lang)
  if slug in (*GUIDES,LFD,TRIAGE,BRIEF):
   msg='有类似但不同的业务流程？先讨论诊断范围。' if lang=='zh' else 'A related but different workflow? Start with a diagnostic scope.'
   body+=f'<div class="wrap hl-service-handoff"><p>{msg}</p>{diagnosis_link(lang,"hl-biz-text")}</div>'
  base='/' if lang=='zh' else '/en/'
  def url(s):return '/zh/' if lang=='zh' and not s else base+(s+'/' if s else '')
  if PRODUCTION or slug!='solutions':
   lastmod = f'<lastmod>{modified[slug]}</lastmod>' if slug in modified else ''
   sitemap_entries.append(f'<url><loc>{ORIGIN}{url(slug)}</loc>{lastmod}</url>')
  en_labels={'':'Home','services':'Services','freight-assistant':'Freight assistant','demo':'Demo','how-it-works':'How it works','solutions':'Examples','data-factory':'Data factory','research':'Field notes','faq':'FAQ','contact':'Inquire' if INTAKE_ENABLED else 'Contact'}
  def nav_link(s,label):
   style=' class="hl-nav-contact"' if s=='contact' else ''
   current=' aria-current="page"' if s==slug else ''
   return f'<a{style} href="{url(s) if s!='services' else url('')+'#hl-service-choices'}"{current}>{en_labels[s] if lang=="en" else label}</a>'
  links=''.join(nav_link(s,label) for s,label in nav)
  contact_link=nav_link('contact','提交需求' if INTAKE_ENABLED else '联系合作')
  if lang=='en':body=body.replace('href="/contact/"','href="/en/contact/"').replace('href="/how-it-works/"','href="/en/how-it-works/"').replace('href="/data-factory/"','href="/en/data-factory/"')
  other=('/en/' if lang=='zh' else '/')+(slug+'/' if slug else '')
  if lang=='en' and not slug:other='/zh/'
  switch=f'<a class="language" href="{other}" data-language="{"en" if lang=="zh" else "zh"}" lang="{"en" if lang=="zh" else "zh-CN"}" aria-label="{"EN · Switch to English" if lang=="zh" else "切换到中文"}">{"EN" if lang=="zh" else "中文"}</a>'
  page_title=TITLES[slug][lang=='en']
  desc,seo=metadata(lang,slug,page_title)
  robots='index,follow' if PRODUCTION else 'noindex,nofollow'
  solution_style='<link rel="stylesheet" href="/assets/solutions.css">' if slug in ('solutions','freight-assistant') else ''
  intake_script='<script defer src="/assets/intake.js"></script>' if slug=='contact' and INTAKE_ENABLED else ''
  freight_script='<script defer src="/assets/freight-workflow.js"></script>' if slug in ('solutions','freight-assistant') else ''
  # demo.css stays last on the demo page, so shared overrides in business.css use `body`-level specificity.
  demo_style='<link rel="stylesheet" href="/assets/demo.css">' if slug=='demo' else ''
  showroom_script='<script defer src="/assets/showroom.js"></script>' if not slug else ''
  demo_script='<script defer src="/assets/demo.js"></script>' if slug=='demo' else ''
  guide_assets='<link rel="stylesheet" href="/assets/freight-practice.css">' if slug in GUIDES else ''
  if slug==BRIEF:
   guide_assets='<link rel="stylesheet" href="/assets/morning-brief.css"><script type="module" src="/assets/morning-brief.js"></script>'
  if slug==TRIAGE:
   guide_assets='<link rel="stylesheet" href="/assets/freight-triage.css"><script type="module" src="/assets/freight-triage.js"></script>'
  if slug==LFD:
   guide_assets='<link rel="stylesheet" href="/assets/lfd-checker.css"><script type="module" src="/assets/lfd-checker.js"></script>'
  if slug=='freight-email-automation':
   guide_assets+='<script defer src="/assets/freight-practice.js"></script>'
  home_style='<link rel="stylesheet" href="/assets/landing.css">' if not slug else ''
  architecture_style='<link rel="stylesheet" href="/assets/architecture.css">' if slug in ('','how-it-works') else ''
  home_scripts='<script defer src="/assets/evolution.js"></script><script defer src="/assets/video.js"></script>' if not slug else ''
  html=f'''<!doctype html><html lang="{'zh-CN' if lang=='zh' else 'en'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(page_title)} | HarnessLoop</title><meta name="description" content="{desc}"><meta name="robots" content="{robots}">{seo}<meta name="generator" content="HarnessLoop static site"><meta name="theme-color" content="#f8f7f2"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="preload" href="/assets/fonts/instrument-sans-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/style.css">{solution_style}<link rel="stylesheet" href="/assets/business.css">{demo_style}<link rel="stylesheet" href="/assets/studio.css"><link rel="stylesheet" href="/assets/site.css">{home_style}{guide_assets}{architecture_style}{demo_script}{intake_script}<script defer src="/assets/app.js"></script>{home_scripts}<script defer src="/assets/motion.js"></script>{freight_script}{showroom_script}</head><body class="hl-studio"><a class="skip" href="#main">{'跳转到主要内容' if lang=='zh' else 'Skip to content'}</a><header><div class="wrap nav"><a class="brand" href="{url('')}" aria-label="HarnessLoop {'首页' if lang=='zh' else 'home'}"><span class="logo" aria-hidden="true"></span>HarnessLoop</a><nav class="navlinks" id="navigation" aria-label="{'主导航' if lang=='zh' else 'Main navigation'}">{links}</nav><div class="navtools">{switch}{contact_link}<button class="menu" aria-label="{'切换导航' if lang=='zh' else 'Toggle navigation'}" aria-expanded="false" aria-controls="navigation"><span aria-hidden="true"></span></button></div></div></header><main id="main">{body}{(cta() if lang=='zh' else en_cta().replace('href="/contact/"','href="/en/contact/"')) if slug not in ['','contact','privacy','solutions','demo','freight-assistant','freight-email-automation','shipment-exception-management',LFD,TRIAGE,BRIEF,*SERVICE_SLUGS] else ''}</main><footer class="site-foot"><div class="wrap footer-grid">
    <div><a class="brand" href="{url('')}"><span class="logo" aria-hidden="true"></span>HarnessLoop</a>
    <p>{'按业务定制的私有 AI 助手' if lang=='zh' else 'Private AI assistants built around your work.'}</p></div>
    <div class="footer-links"><a href="{url(SERVICE_SLUGS[0])}">{'业务自动化' if lang=='zh' else 'Workflow automation'}</a><a href="{url(SERVICE_SLUGS[1])}">{'智能体可靠性' if lang=='zh' else 'Agent reliability'}</a><a href="{url(SERVICE_SLUGS[2])}">{'业务流程诊断' if lang=='zh' else 'Workflow diagnosis'}</a><a href="{url('freight-assistant')}">{'货代助手' if lang=='zh' else 'Freight assistant'}</a><a href="{url('research')}">{'实践笔记' if lang=='zh' else 'Field notes'}</a><a href="{url('data-factory')}">{'数据工厂' if lang=='zh' else 'Data factory'}</a><a href="{url('faq')}">{'常见问题' if lang=='zh' else 'FAQ'}</a><a href="{url('privacy')}">{'隐私说明' if lang=='zh' else 'Privacy'}</a></div>
    <a class="footer-mail" href="mailto:contact@harnessloop.ai">contact@harnessloop.ai</a></div>
    <div class="wrap footer-base"><span>© 2026 HarnessLoop</span><span>{'一次性部署 · 年度维保 · 无按坐席订阅' if lang=='zh' else 'One-time setup · Annual maintenance · No per-seat subscription'}</span></div></footer>{analytics_script}</body></html>'''
  html=html.replace(' <span>↗</span>','').replace('<span>↗</span>','').replace(' ↗','').replace('↗','')
  path=root/('en' if lang=='en' else ('zh' if not slug else ''))/slug/'index.html';path.parent.mkdir(parents=True,exist_ok=True);path.write_text(html)
(root/'robots.txt').write_text('User-agent: *\nDisallow: /api/\nAllow: /\nSitemap: '+ORIGIN+'/sitemap.xml\n' if PRODUCTION else 'User-agent: *\nDisallow: /\n')
(root/'index.html').write_text((root/'en/index.html').read_text())
(root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(sitemap_entries)+'</urlset>')
(root/'404.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Page not found | HarnessLoop</title><link rel="stylesheet" href="/assets/style.css"><link rel="stylesheet" href="/assets/site.css"></head><body><main class="wrap subhero"><p>404</p><h1>Page not found / 页面不存在</h1><p>This page may have moved. / 页面可能已移动。</p><a class="btn" href="/zh/">中文首页</a> <a class="btn secondary" href="/en/">English home</a></main></body></html>')
