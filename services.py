"""Two buyer-oriented, bilingual service pages; one explicit non-binding diagnostic path."""
from html import escape

WORKFLOW = 'ai-agent-workflow-automation'
RELIABILITY = 'agent-harness-evaluation-reliability'
SERVICE_SLUGS = (WORKFLOW, RELIABILITY)
TITLES = {
    WORKFLOW: ['企业 AI Agent 工作流自动化', 'AI Agent Workflow Automation'],
    RELIABILITY: ['Agent Harness 评测与可靠性改造', 'Agent Harness Evaluation & Reliability'],
}
DESCRIPTIONS = {
    WORKFLOW: ['从真实工作流程出发，定制可验收的企业 AI 智能体。对接授权系统，保留来源、人工审批与异常交接，先诊断再试点。',
               'Build a custom AI agent for a real business workflow. Connect approved systems, preserve evidence, hand exceptions to people, then verify a scoped pilot.'],
    RELIABILITY: ['现有 Agent 反复出错？定位数据、工具、Skill、指令和代码问题，建立评测集、回归检查、人工接管和发布标准。',
                  'Diagnose recurring AI agent failures across data, tools, skills, instructions and code. Build evaluations, regression checks, handoffs and release criteria.'],
}

COPY = {
 'en': {
   'choose':'Two ways to improve a business workflow',
   'choose_lead':'Start with a process that needs automation, or make an existing agent more reliable. The same FDE approach applies across industries.',
   'links':('Explore workflow automation','Explore agent reliability'),
   'diag':'Request a workflow diagnosis',
   'disclaimer':'Initial discussion is free. A paid diagnostic, pilot and implementation are separately scoped and quoted. No automatic purchase or commitment.',
   'sample':'Synthetic example · illustrative, not a customer result',
   'deliver':'What you receive at each stage',
   'accept':'Acceptance criteria',
   'accept_note':'We agree on thresholds with the workflow owner before testing. These examples are proposed checks, not measured customer results.',
   'inputs':'Input and evidence', 'output':'Output and handoff', 'boundary':'Failure boundary',
   'next':'Bring one workflow or one recurring failure.',
   'steps':(
      ('01 · Paid diagnostic', 'After a free initial discussion, agree a written scope and quote. Receive a current/target process map, dependency and risk checklist, baseline and a pilot recommendation.'),
      ('02 · Scoped pilot', 'Receive a working limited-scope harness, representative evaluation cases and a comparison with the baseline. Run in parallel with people before enabling real actions.'),
      ('03 · Production delivery', 'Only after agreed acceptance: approved tool permissions, runbook, monitoring, rollback and a plan for new failures and regression checks. A separate quote applies.')
   ),
   WORKFLOW:{
      'tag':'FOR BUSINESS AND OPERATIONS TEAMS',
      'head':'AI Agent Workflow Automation',
      'lead':'Turn a repetitive process spanning inboxes, documents and business systems into a traceable assistant. We map the work with your team, use ordinary code for fixed rules and give the agent only the judgment and tools it needs.',
      'card':'Build a new workflow assistant that can explain its output, flag missing evidence and hand work to the right owner.',
      'fit':'Where this helps',
      'use_cases':(
        ('Operations inbox','Match a request to the correct record and identify missing details before a person approves an action.'),
        ('Document intelligence','Extract structured facts from approved documents, preserve source passages and route ambiguous cases for review.'),
        ('Service coordination','Compare case status across systems, produce a follow-up list and make the next owner explicit.')
      ),
      'example_title':'One ticket, two records, one unresolved exception',
      'example':(
        'An operations inbox reports a revised deadline for record A. The register also contains record B under the same reference. The message does not mention B.',
        'A draft action list shows the source, the proposed change for A, B’s unchanged deadline and the person who must confirm the new date.',
        'If the required system is unavailable or the record match is ambiguous, stop the affected action and create a review item. Do not write back or notify a customer automatically.'
      ),
      'checks':('No cross-record updates in the agreed high-risk cases.','Every material change has a source and review status.','Compare elapsed human time including review and rework with the current workflow.'),
      'proof':('Try a freight workflow','freight-email-automation/','See the medical-literature example','solutions/#hl-sample-medical'),
   },
   RELIABILITY:{
      'tag':'FOR TEAMS WITH AN EXISTING AI AGENT',
      'head':'Agent Harness Evaluation & Reliability',
      'lead':'If your assistant works in a demo but fails on real cases, stop patching prompts blindly. We help isolate the first failing step, establish an evaluation baseline and test changes against both the original failure and previously correct cases.',
      'card':'Make an existing agent testable, diagnosable and safer to operate. Fix the cause rather than add another prompt.',
      'fit':'What we examine',
      'use_cases':(
        ('Inputs and tools','Was the required source fetched, mapped and delivered? Did the tool return incomplete or stale data?'),
        ('Knowledge, skills and instructions','Can the agent choose the right procedure, preserve uncertainty and cite the evidence that supports the output?'),
        ('Runtime and output code','Did state, time zones, permissions, retries, parsing or delivery change a correct intermediate answer into a wrong result?')
      ),
      'example_title':'A missing qualifier changes the meaning',
      'example':(
        'A synthetic purchase order says “15 business days”. The baseline extraction returns “15 days”, despite having the complete source.',
        'A candidate preserves the original qualifier and references the exact source line. The error becomes a regression case; a separate held-out set checks for new omissions.',
        'An isolated corrected example is not enough to release. If high-risk cases still fail, keep the action read-only or human-reviewed and record who approves the next release.'
      ),
      'checks':('Define acceptable quality and prohibited critical errors with the business owner.','Replay failures and previously correct examples; test on held-out representative cases.','Record version, sources, trigger, tools and handoff; validate rollback and review burden before widening permission.'),
      'proof':('Try the extraction and evidence-check demo','data-factory/','Read the evaluation field notes','research/')
   },
 },
 'zh': {
   'choose':'两种方式，解决真实业务问题',
   'choose_lead':'无论是新建智能体，还是让现有智能体变得更可靠，我们采用同一套 FDE 方法深入业务、验证并持续迭代。',
   'links':('了解工作流自动化','了解智能体可靠性改造'),
   'diag':'申请业务流程诊断',
   'disclaimer':'初次沟通免费。付费诊断、试点和正式实施分别约定范围和报价，确认后才开始，不会自动收费或产生购买承诺。',
   'sample':'合成示例 · 仅用于说明方法，不代表客户实绩',
   'deliver':'每个阶段你能拿到什么',
   'accept':'验收标准',
   'accept_note':'测试前和业务负责人共同确定门槛。以下为拟定的验收检查项，而非已验证的客户结果。',
   'inputs':'输入与证据', 'output':'输出与交接', 'boundary':'失败边界',
   'next':'从一项工作流程或一个反复出现的错误开始。',
   'steps':(
      ('01 · 付费诊断','先免费沟通并确认书面范围与报价。交付现状与目标流程图、依赖和风险清单、业务基线及试点建议。'),
      ('02 · 小范围试点','交付限定范围的可运行 Harness、代表性评测案例与基线对比。先与人工并行验证，再决定开放真实操作。'),
      ('03 · 正式交付','约定验收通过后，交付已批准的工具权限、运行手册、监控、回退及后续错例与回归机制，单独报价。')
   ),
   WORKFLOW:{
      'tag':'适合业务和运营团队',
      'head':'企业 AI Agent 工作流自动化',
      'lead':'将横跨邮箱、文档和业务系统的重复工作做成可追溯的助手。先和业务团队摸清流程，固定规则交给程序，需要判断的环节才交给 AI，并配置必要的工具和人工审批。',
      'card':'构建新的业务助手，给出有依据的结果、识别缺失信息，并把异常交给正确的负责人。',
      'fit':'适用场景',
      'use_cases':(
        ('运营邮件','将需求归到正确的业务记录，发现信息缺失，关键操作由人员批准。'),
        ('文档智能','从获授权的文档提取结构化信息，保留原文出处，将歧义交给人工复核。'),
        ('服务流程协同','核对跨系统的任务状态，生成待办清单，明确交接责任人。')
      ),
      'example_title':'一票两条记录，仍有一个待核异常',
      'example':(
        '业务邮箱通知记录 A 的截止时间已调整；台账同一参考号下还有记录 B，但来信未提及 B。',
        '生成待办草稿：显示原始来源、A 的调整建议、B 的原截止和负责确认新日期的人员。',
        '必要系统不可用或记录匹配不确定时，停止受影响的操作并生成待核事项；不自动修改正式记录或通知客户。'
      ),
      'checks':('约定的高风险案例中不得出现串记录。','每个重要改动均有可查证的来源及复核状态。','将人工复核和返工计入，对比新旧流程的净耗时。'),
      'proof':('试用货代邮件归票示例','freight-email-automation/','查看医学文献示例','solutions/#hl-sample-medical'),
   },
   RELIABILITY:{
      'tag':'适合已有 AI 助手的团队',
      'head':'Agent Harness 评测与可靠性改造',
      'lead':'演示能跑，真实任务却反复出错？不再盲目给提示词打补丁。定位第一个失败环节，建立评测基线，并对错例和原本正确的案例同时回归验证。',
      'card':'让现有智能体可评测、可诊断、可持续运营。针对根因改造，而非继续堆提示词。',
      'fit':'我们会检查哪些环节',
      'use_cases':(
        ('输入与工具','必要来源是否真正获取、映射并传入？工具返回的资料是否不完整或过期？'),
        ('知识、Skill 和指令','助手会不会选错流程、丢掉不确定性，或使用不支持结论的证据？'),
        ('运行状态与输出程序','状态、时区、权限、重试、解析或交付是否把正确的中间结果变成错误输出？')
      ),
      'example_title':'漏一个限定词，交付日期就变了',
      'example':(
        '合成采购单写了“15 个工作日”，基线在拿到完整原文的情况下却抽成“15 天”。',
        '候选版本保留时间单位并引用原文行，将错例加入回归集；用独立留出案例检查是否产生新的遗漏。',
        '单一错例修复不足以放行；高风险问题仍存在时保持只读或强制人工复核，并记录谁批准下一版。'
      ),
      'checks':('与业务负责人明确质量及不可接受的关键错误。','重放错例与原正确案例，并使用代表性留出案例检验。','保留版本、来源、触发、工具、人工交接，扩大权限前验证回退和复核负担。'),
      'proof':('试用原文提取与核对演示','data-factory/','阅读评测实践笔记','research/')
   },
 }
}

def _base(lang): return '/en/' if lang == 'en' else '/'

def diagnosis_link(lang, cls='btn'):
    return f'<a class="{cls}" href="{_base(lang)}contact/#workflow-diagnosis">{escape(COPY[lang]["diag"])}</a>'

def home_services(lang):
    c = COPY[lang]; base = _base(lang)
    cards = ''.join(f'<article class="hl-service-card"><span class="hl-service-number">0{i+1}</span><h3>{escape(c[s]["head"])}</h3><p>{escape(c[s]["card"])}</p><a class="hl-biz-text" href="{base+s}/">{escape(c["links"][i])}</a></article>' for i,s in enumerate(SERVICE_SLUGS))
    return f'<section class="wrap hl-service-choices" id="hl-service-choices" aria-labelledby="service-choices-title"><h2 id="service-choices-title">{escape(c["choose"])}</h2><p class="hl-home-lead">{escape(c["choose_lead"])}</p><div class="hl-service-grid">{cards}</div></section>'

def service_body(lang, slug):
    c=COPY[lang]; d=c[slug]; base=_base(lang)
    other=RELIABILITY if slug==WORKFLOW else WORKFLOW
    cases=''.join(f'<article class="hl-service-card"><h3>{escape(k)}</h3><p>{escape(v)}</p></article>' for k,v in d['use_cases'])
    fields=''.join(f'<div><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>' for k,v in zip((c['inputs'],c['output'],c['boundary']),d['example']))
    checks=''.join(f'<li>{escape(v)}</li>' for v in d['checks'])
    stages=''.join(f'<article class="hl-service-card"><h3>{escape(k)}</h3><p>{escape(v)}</p></article>' for k,v in c['steps'])
    p=d['proof']; proof=''.join(f'<a class="hl-biz-text" href="{base+p[i+1]}">{escape(p[i])}</a>' for i in (0,2))
    return f'''<div class="hl-service-page"><section class="wrap subhero hl-service-hero">
      <p class="eyebrow">{escape(d['tag'])}</p><h1>{escape(d['head'])}</h1><p class="lead">{escape(d['lead'])}</p>
      <div class="actions">{diagnosis_link(lang)}<a class="textlink" href="#service-example">{'See an example' if lang=='en' else '查看示例'}</a></div>
      <p class="micro">{escape(c['disclaimer'])}</p></section>
      <section class="wrap hl-service-section"><h2>{escape(d['fit'])}</h2><div class="hl-service-grid hl-service-three">{cases}</div></section>
      <section class="wrap hl-service-section" id="service-example"><p class="eyebrow">{escape(c['sample'])}</p><h2>{escape(d['example_title'])}</h2>
        <div class="hl-service-evidence"><dl>{fields}</dl><div><h3>{escape(c['accept'])}</h3><ul>{checks}</ul><p class="micro">{escape(c['accept_note'])}</p></div></div>
        <p class="hl-service-proof">{proof}</p></section>
      <section class="wrap hl-service-section" id="service-deliverables"><h2>{escape(c['deliver'])}</h2><div class="hl-service-grid hl-service-three">{stages}</div><p class="micro">{escape(c['disclaimer'])}</p></section>
      <section class="hl-biz-final"><div class="wrap hl-biz-final-grid"><div><h2>{escape(c['next'])}</h2><p><a class="hl-biz-text" href="{base+other}/">{escape(c[other]['head'])}</a></p></div>{diagnosis_link(lang,'hl-biz-button')}</div></section></div>'''

def add_services(pages, lang):
    for slug in SERVICE_SLUGS:
        pages[slug] = (COPY[lang][slug]['head'],service_body(lang,slug))
