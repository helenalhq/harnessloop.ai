"""Three distinct bilingual buyer-intent pages; one non-binding inquiry path."""
from html import escape

WORKFLOW = 'ai-agent-workflow-automation'
RELIABILITY = 'agent-harness-evaluation-reliability'
DIAGNOSIS = 'ai-workflow-diagnosis'
SERVICE_SLUGS = (WORKFLOW, RELIABILITY, DIAGNOSIS)
TITLES = {
    WORKFLOW: ['企业 AI Agent 工作流自动化', 'AI Agent Workflow Automation'],
    RELIABILITY: ['Agent Harness 评测与可靠性改造', 'Agent Harness Evaluation & Reliability'],
    DIAGNOSIS: ['企业 AI 工作流诊断与试点规划', 'AI Workflow Diagnosis & Pilot Scope'],
}
DESCRIPTIONS = {
    WORKFLOW: ['从真实工作流程出发，定制可验收的企业 AI 智能体。对接授权系统，保留来源、人工审批与异常交接，先诊断再试点。',
               'Build a custom AI agent for a real business workflow. Connect approved systems, preserve evidence, hand exceptions to people, then verify a scoped pilot.'],
    RELIABILITY: ['现有 Agent 反复出错？定位数据、工具、Skill、指令和代码问题，建立评测集、回归检查、人工接管和发布标准。',
                  'Diagnose recurring AI agent failures across data, tools, skills, instructions and code. Build evaluations, regression checks, handoffs and release criteria.'],
    DIAGNOSIS: ['不确定哪一步值得用 AI？先梳理真实业务流程、风险、数据与验收基线，获得可独立使用的诊断报告与试点建议。',
                'Not sure what to automate? Scope one workflow, map dependencies, estimate review burden, define acceptance criteria and receive a standalone diagnostic and pilot recommendation.'],
}

COPY = {
 'en': {
   'choose':'Three ways to work with HarnessLoop',
   'choose_lead':'Build a new agent for a real workflow, improve one you already have, or start by testing whether automation is worth pursuing. The same FDE approach applies across industries.',
   'links':('Explore workflow automation','Explore agent reliability','Explore workflow diagnosis'),
   'fde':'Our Forward Deployed Engineering (FDE) approach starts alongside the people who do the work. Map the actual task, agree evidence and acceptance checks, then evolve the harness through verified changes. A model, tools, context and human controls are parts of the harness; it is not just a prompt.',
   'questions':'Questions before you start',
   'related':'Other ways to work with us',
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
      'lead':'HarnessLoop builds custom enterprise AI agents around a specific operational workflow. We turn work spanning inboxes, documents and business systems into a traceable assistant, with ordinary code for fixed rules and AI only for the judgment it needs.',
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
      'questions':(
        ('Can you build an AI agent around our existing systems?', 'Yes, when the approved interfaces and access are suitable. We first inspect the workflow, data, permissions and exception handling. No access or deployment is promised before a feasibility check.'),
        ('Will it replace people or write into our systems?', 'We prefer fixed software for deterministic steps. The first pilot produces traceable drafts or recommendations and routes exceptions to a named reviewer; external writes or messages require a separately agreed approval boundary.'),
        ('What relevant examples can I see?', 'The freight workflow demonstrates shipment-level evidence and the medical-literature example shows source-linked document handling. Both are illustrative synthetic examples, not claimed live client deployments or measured results.')
      ),
   },
   RELIABILITY:{
      'tag':'FOR TEAMS WITH AN EXISTING AI AGENT',
      'head':'Agent Harness Evaluation & Reliability',
      'lead':'Need an AI agent reliability and evaluation architect for a system that works in a demo but fails on real cases? Start with a scoped agent audit and production-readiness assessment: isolate the first failing step, establish an evaluation baseline and test both the original failure and previously correct cases.',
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
      'proof':('Try the extraction and evidence-check demo','data-factory/','See the medical-literature example','solutions/#hl-sample-medical'),
      'questions':(
        ('Can you improve an existing agent without replacing it?', 'The first diagnostic locates a failure in inputs, tools, rules, prompts, skills, runtime or output code. We keep components that work; changes require evidence rather than a full rewrite.'),
        ('What does a reliability engagement deliver?', 'A reproducible failure trace from the agent audit, documented risk and baseline, scenario test cases with held-out evaluation and regression results, candidate fixes, human handoff checks, and a production-readiness and rollback decision with the business owner. For released changes, define a continuous improvement plan. Scope and access are agreed first.'),
        ('How will we measure accuracy?', 'No universal accuracy threshold is promised. Measure source-supported output, critical errors, review burden and net elapsed time against the same baseline. A high average does not excuse a prohibited critical failure.')
      ),
   },
   DIAGNOSIS:{
      'tag':'FOR TEAMS DECIDING WHAT TO AUTOMATE',
      'head':'AI Workflow Diagnosis & Pilot Scope',
      'lead':'A paid workflow diagnosis is a standalone decision deliverable, after a free initial conversation. Before building an AI agent, we map one real workflow with your team, compare fixed software, AI and human review, and determine whether a scoped pilot is worth the investment.',
      'card':'Before committing to a build, identify a valuable workflow, assess its dependencies and risks, and leave with a pilot or stop recommendation.',
      'fit':'Good reasons to start here',
      'use_cases':(
        ('Not sure what is worth automating','Compare the frequency, delay, rework and error impact of one task and identify where simple rules may already solve it.'),
        ('Systems and permissions are unclear','Name the source of truth, owner, required interfaces, approved data and what must stay read-only.'),
        ('Need a credible trial scope','Set a baseline, define what a useful output looks like and what errors must never be accepted, then agree how to evaluate the pilot.')
      ),
      'example_title':'A weekly reconciliation: is it worth an agent?',
      'example':(
        'A synthetic operations team manually compares three reports, resolves missing references, and asks a supervisor about disagreements. The team has not measured how often these exceptions occur.',
        'The diagnostic maps who does what, identifies deterministic matches versus ambiguous cases, lists the missing evidence and measurement plan, and provides a bounded pilot or stop recommendation.',
        'If the team cannot share approved examples, prove a meaningful business benefit or nominate a reviewer, recommend not building yet. No implementation commitment or automatic charge.'
      ),
      'checks':('The workflow owner confirms the current process, source of truth and proposed target.','Baseline and error categories are measurable or explicitly unknown with a plan to measure them.','The written decision states proceed, narrow scope, defer or stop, with dependencies and approval boundaries.'),
      'proof':('See synthetic freight and medical-document examples','solutions/','Read the evaluation field notes','research/'),
      'stages':(
        ('01 · Free initial discussion','Describe one workflow without confidential files. We discuss the objective, what is known, and whether a separate diagnostic is appropriate.'),
        ('02 · Standalone paid diagnostic','If a written scope and quote are accepted, receive the process and dependency map, risk and data boundary checklist, baseline proposal and decision memo. This is useful whether or not you continue.'),
        ('03 · Your decision','Review the evidence with the workflow owner. A later pilot or implementation is optional, separately scoped and quoted; stop or defer if readiness or value is insufficient.')
      ),
      'questions':(
        ('Is the diagnosis the same as building a pilot?', 'No. The diagnosis gives you a decision memo and testable pilot scope. It does not include building the pilot, connecting production systems or implementing the recommendations.'),
        ('What should we share first?', 'An anonymized task description, systems involved, a known bottleneck or repeated failure, and what would count as a good outcome. Do not send live customer records, medical information or credentials.'),
        ('How much does a diagnostic cost?', 'The initial discussion is free. If suitable, we agree the written diagnostic scope, deliverables and quote before paid work starts. There is no automatic charge or obligation to proceed.')
      ),
   },
 },
 'zh': {
   'choose':'三种合作方式，解决真实业务问题',
   'choose_lead':'新建业务助手、提升已有智能体的可靠性，或先判断是否值得自动化：跨行业采用同一套 FDE 方法。',
   'links':('了解工作流自动化','了解智能体可靠性改造','了解业务流程诊断'),
   'fde':'我们的现场交付工程（Forward Deployed Engineering，FDE）方法始于一线人员的真实作业。共同梳理任务、证据与验收检查，再持续验证改进。Harness 包含模型、工具、上下文和人工边界，不只是提示词。',
   'questions':'合作前常见问题',
   'related':'其他合作方式',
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
      'lead':'哈洛智能围绕企业实际业务流程定制 AI Agent。将横跨邮箱、文档和业务系统的重复工作做成可追溯的助手，固定规则交给程序，需要判断的环节才交给 AI，并配置必要的工具与人工审批。',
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
      'questions':(
        ('能围绕现有业务系统定制 AI 助手吗？','如果获准接口与访问权限可行，可以。我们先梳理实际工作、数据、权限及异常交接；未经可行性验证，不承诺接入或上线。'),
        ('助手会直接替代人工或写入系统吗？','确定性步骤优先采用程序。首次试点产出可追溯草稿、建议并将异常交给指定复核人；正式写入或对外发信必须另行约定审批边界。'),
        ('有什么业务示例可看？','货代示例展示逐柜证据，医学文献示例展示带原文来源的文档处理；均为合成演示，不代表已正式上线的客户项目或实测业绩。')
      ),
   },
   RELIABILITY:{
      'tag':'适合已有 AI 助手的团队',
      'head':'Agent Harness 评测与可靠性改造',
      'lead':'演示能跑，真实任务却反复出错？如果你需要一位 AI Agent 可靠性与评测架构师，不再盲目给提示词打补丁。先做限定范围的智能体审计和生产就绪评估，定位第一个失败环节，建立基线，同时回归验证错例和原本正确的案例。',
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
      'proof':('试用原文提取与核对演示','data-factory/','查看医学文献示例','solutions/#hl-sample-medical'),
      'questions':(
        ('不重写已有 Agent，能否改进它？','诊断先定位输入、工具、规则、提示词、Skill、运行状态或输出程序出错的环节。保留运行良好的部分，依据实际错例决定改动，而非全部重建。'),
        ('可靠性改造能拿到哪些交付物？','审计中可重放的失败记录、风险与基线、场景测试案例、独立留出评测和回归结果、候选改进、人工交接验证，以及与业务负责人明确的生产就绪和回退方案。发布后制定持续改进计划；具体范围和权限先约定。'),
        ('能保证达到某一准确率吗？','不做通用准确率承诺。与同一基线对比证据支持情况、关键错误、人工复核负担及净耗时；平均分高不能抵消不可接受的关键错误。')
      ),
   },
   DIAGNOSIS:{
      'tag':'适合正判断哪些工作值得 AI 改造的团队',
      'head':'企业 AI 工作流诊断与试点规划',
      'lead':'企业工作流诊断是一项独立交付的付费决策服务，先免费初步沟通。在开发 Agent 之前，和一线团队梳理一项真实流程，比较程序、AI 与人工复核三种方式，判断是否值得投入可验证的小范围试点。',
      'card':'承诺开发之前，先确认一个有价值的流程、依赖条件和风险，拿到可独立使用的诊断结果及试点或停止建议。',
      'fit':'这三种情况适合先做诊断',
      'use_cases':(
        ('不确定哪些环节值得自动化','对比单项任务的频率、延误、返工和错误影响，识别可用普通程序处理的确定性规则。'),
        ('系统与权限条件尚不清楚','明确权威数据来源、负责人、所需接口、获准数据和应保持只读的环节。'),
        ('需要可信的试点范围','建立基线，约定什么输出才有价值、哪些错误不可接受，以及如何评估试点。')
      ),
      'example_title':'每周三份报表核对，值得用 Agent 吗？',
      'example':(
        '合成业务团队每周手工比较三份报表，找出缺失编号、请主管判断冲突，但尚未统计异常频率。',
        '诊断梳理各角色工作、确定性规则与语义歧义，列出缺失证据、测量计划，给出限定范围的试点建议或停止建议。',
        '无法共享授权样本、证明业务价值或明确复核人时，建议暂缓开发。诊断不承诺实施，也不会自动收费。'
      ),
      'checks':('实际业务负责人确认现状流程、权威数据来源及目标。','基线和错误分类可量化；未知项明确记录并约定测量计划。','书面结论明确推进、缩小范围、暂缓或停止及其依据、依赖与审批边界。'),
      'proof':('查看货代与医学文档合成示例','solutions/','阅读评测实践笔记','research/'),
      'stages':(
        ('01 · 免费初步沟通','用不含机密信息的描述说明一项流程，共同判断目标、已知信息及是否适合独立开展诊断。'),
        ('02 · 独立付费诊断','书面范围和报价确认后，交付流程和依赖图、风险与数据边界清单、基线建议与决策备忘录；无论是否继续实施均可独立使用。'),
        ('03 · 由你决定是否继续','和业务负责人审查证据。后续试点和实施可选择、另行约定范围及报价；条件或价值不足时建议停止或暂缓。')
      ),
      'questions':(
        ('诊断是否包含试点开发？','不包含。诊断交付决策备忘录和可验证的试点范围，不负责连接生产系统、开发试点或实施建议。'),
        ('首次需要提供什么？','匿名化任务说明、涉及系统、已知瓶颈或反复错误，以及什么结果才算合格。不要提交真实客户数据、病历、账号或密码。'),
        ('诊断怎么收费？','初步沟通免费。如果适合开展诊断，会先约定书面范围、交付物及报价再开展付费工作。不会自动收费，也没有后续实施承诺。')
      ),
   },
 }
}

def _base(lang): return '/en/' if lang == 'en' else '/'

def diagnosis_link(lang, cls='btn'):
    return f'<a class="{cls}" href="{_base(lang)}contact/#workflow-diagnosis">{escape(COPY[lang]["diag"])}</a>'

def home_services(lang):
    c = COPY[lang]; base = _base(lang)
    cards = ''.join(f'<article class="hl-service-card"><span class="hl-service-number">0{i+1}</span><h3>{escape(c[s]["head"])}</h3><p>{escape(c[s]["card"])}</p><a class="hl-biz-text" href="{base+s}/">{escape(c["links"][i])}</a></article>' for i,s in enumerate(SERVICE_SLUGS))
    return f'<section class="wrap hl-service-choices" id="hl-service-choices" aria-labelledby="service-choices-title"><h2 id="service-choices-title">{escape(c["choose"])}</h2><p class="hl-home-lead">{escape(c["choose_lead"])}</p><div class="hl-service-grid hl-service-three">{cards}</div></section>'

def service_body(lang, slug):
    c=COPY[lang]; d=c[slug]; base=_base(lang)
    related=''.join(f'<a class="hl-biz-text" href="{base+other}/">{escape(c[other]["head"])}</a>' for other in SERVICE_SLUGS if other != slug)
    cases=''.join(f'<article class="hl-service-card"><h3>{escape(k)}</h3><p>{escape(v)}</p></article>' for k,v in d['use_cases'])
    fields=''.join(f'<div><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>' for k,v in zip((c['inputs'],c['output'],c['boundary']),d['example']))
    checks=''.join(f'<li>{escape(v)}</li>' for v in d['checks'])
    stages=''.join(f'<article class="hl-service-card"><h3>{escape(k)}</h3><p>{escape(v)}</p></article>' for k,v in d.get('stages',c['steps']))
    questions=''.join(f'<article class="hl-service-card"><h3>{escape(q)}</h3><p>{escape(a)}</p></article>' for q,a in d['questions'])
    p=d['proof']; proof=''.join(f'<a class="hl-biz-text" href="{base+p[i+1]}">{escape(p[i])}</a>' for i in (0,2))
    return f'''<div class="hl-service-page"><section class="wrap subhero hl-service-hero">
      <p class="eyebrow">{escape(d['tag'])}</p><h1>{escape(d['head'])}</h1><p class="lead">{escape(d['lead'])}</p>
      <div class="actions">{diagnosis_link(lang)}<a class="textlink" href="#service-example">{'See an example' if lang=='en' else '查看示例'}</a></div>
      <p class="micro">{escape(c['disclaimer'])}</p><p class="lead">{escape(c['fde'])}</p></section>
      <section class="wrap hl-service-section"><h2>{escape(d['fit'])}</h2><div class="hl-service-grid hl-service-three">{cases}</div></section>
      <section class="wrap hl-service-section" id="service-example"><p class="eyebrow">{escape(c['sample'])}</p><h2>{escape(d['example_title'])}</h2>
        <div class="hl-service-evidence"><dl>{fields}</dl><div><h3>{escape(c['accept'])}</h3><ul>{checks}</ul><p class="micro">{escape(c['accept_note'])}</p></div></div>
        <p class="hl-service-proof">{proof}</p></section>
      <section class="wrap hl-service-section" id="service-deliverables"><h2>{escape(c['deliver'])}</h2><div class="hl-service-grid hl-service-three">{stages}</div><p class="micro">{escape(c['disclaimer'])}</p></section>
      <section class="wrap hl-service-section" id="service-questions"><h2>{escape(c['questions'])}</h2><div class="hl-service-grid hl-service-three">{questions}</div></section>
      <section class="hl-biz-final"><div class="wrap hl-biz-final-grid"><div><h2>{escape(c['next'])}</h2><p>{escape(c['related'])}</p><p class="hl-service-proof">{related}</p></div>{diagnosis_link(lang,'hl-biz-button')}</div></section></div>'''

def add_services(pages, lang):
    for slug in SERVICE_SLUGS:
        pages[slug] = (COPY[lang][slug]['head'],service_body(lang,slug))
