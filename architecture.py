"""One localized diagram for the website and its downloadable handout."""
from html import escape


COPY = {
    'zh': {
        'label': '交付架构',
        'title': '一台电脑，<wbr>连起你的业务系统',
        'intro': '我们把 AI 助手装在你指定的电脑上，接通你授权的系统，配置好工作流程和输出模板。',
        'how_title': 'AI 助手如何接入<wbr>你的业务系统？',
        'how_intro': '助手在你指定的电脑上运行。负责连接工具、执行步骤和记录结果的这套软件叫作 Harness。',
        'sources': '你授权的系统',
        'inputs': (
            ('mail', '业务邮箱', 'Outlook 邮件与附件', 'Outlook'),
            ('database', '业务系统', 'ERP 订单、CRM 客户资料', 'ERP / CRM'),
            ('sheet', '共享文件', 'Excel 台账与报表', 'Excel 台账'),
        ),
        'computer': '在你的工作电脑上运行',
        'assistant': '你的 AI 助手',
        'tasks': '核对资料 · 标记异常 · 起草回复',
        'or': '或',
        'results': '交给团队复核',
        'outputs': (
            ('report', '工作简报', '汇总变更，附上来源', '可查来源'),
            ('tasks', '异常清单', '标出冲突和待办事项', '列明待办'),
            ('reply', '回复草稿', '由你审核并发送', '待你确认'),
        ),
        'approval': '关键操作由你批准',
        'scope': '图中工具仅为示例。接入哪些系统、哪些数据可以发给云端模型，都由你事先确认。',
        'download': '下载架构图',
    },
    'en': {
        'label': 'What we deliver',
        'title': 'Your tools, connected on one computer',
        'intro': 'We install an AI assistant on your computer, connect the systems you approve, and set up your workflows and templates.',
        'how_title': 'How does your assistant use your tools?',
        'how_intro': 'The assistant runs on a computer you choose. A harness is the software that connects it to your tools, guides each step, and records the results.',
        'sources': 'Approved systems',
        'inputs': (
            ('mail', 'Email', 'Outlook messages and files', 'Outlook'),
            ('database', 'Records', 'ERP orders and CRM data', 'ERP / CRM'),
            ('sheet', 'Shared files', 'Excel sheets and reports', 'Excel'),
        ),
        'computer': 'On your workstation',
        'assistant': 'Your AI assistant',
        'tasks': 'Check records · Flag issues · Draft replies',
        'or': 'or',
        'results': 'For your team to review',
        'outputs': (
            ('report', 'Daily brief', 'Changes with sources', 'With sources'),
            ('tasks', 'Follow-ups', 'Conflicts to resolve', 'Open issues'),
            ('reply', 'Reply drafts', 'You decide what to send', 'For approval'),
        ),
        'approval': 'You approve key actions',
        'scope': 'These tools are examples. You decide which systems to connect and what data a cloud model can receive.',
        'download': 'Download diagram',
    },
}

# Each symbol is decorative. The adjacent HTML carries the name and description.
ICONS = {
    'mail': '''<rect x="5" y="11" width="38" height="27" rx="5" fill="#eef4f7"/>
      <path d="m6 14 15 12q3 2 6 0l15-12M6 36l13-12m23 12L29 24"/>
      <path d="m9 15 13 9q2 1.5 4 0l13-9" stroke-width="4" opacity=".12"/>''',
    'database': '''<path d="M8 13v22c0 4 7 7 16 7s16-3 16-7V13" fill="#e5ebe7"/>
      <path d="M8 24c0 4 7 7 16 7s16-3 16-7"/>
      <ellipse cx="24" cy="13" rx="16" ry="7" fill="#fafbf7"/>
      <path d="M15 24l2 .5M15 35l2 .5" stroke-width="2.6"/>''',
    'sheet': '''<path d="M15 6h14l9 9v24q0 3-3 3H13q-3 0-3-3V10q0-4 5-4Z" fill="#edf3e5"/>
      <path d="M29 6v9h9M16 21h16v14H16zM16 28h16M22 21v14"/><path d="M16 21h16v7H16z" fill="currentColor" opacity=".16"/>''',
    'report': '''<rect x="10" y="6" width="28" height="36" rx="4" fill="#f6ece2"/>
      <path d="M17 14h14m-14 6h9m-9 14v-5m7 5v-8m7 8V23"/><path d="M17 34h14" opacity=".5"/>''',
    'tasks': '''<rect x="9" y="9" width="30" height="33" rx="4" fill="#f4e8d4"/>
      <rect x="18" y="5" width="12" height="7" rx="2" fill="#fffaf2"/>
      <path d="m15 22 2 2 4-5m4 3h8m-8 10h8m-18-1 2 2 4-5"/>''',
    'reply': '''<path d="M27 11H9a4 4 0 0 0-4 4v19a4 4 0 0 0 4 4h29a4 4 0 0 0 4-4v-8" fill="#f7ebe3"/>
      <path d="m6 14 13 10M6 36l11-11m24 11-8-8"/>
      <path d="m36 8 5 5-15 15-7 2 2-7Z" fill="#fffaf3"/><path d="m32 12 5 5"/>''',
}


def _ports(items):
    return ''.join(
        f'''<li class="arch-port arch-{icon}"><svg viewBox="0 0 48 48" width="44" height="44" aria-hidden="true"
          stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none">{ICONS[icon]}</svg>
          <span><strong>{escape(name)}</strong><small class="arch-full">{escape(example)}</small><small class="arch-short">{escape(compact)}</small></span></li>'''
        for icon, name, example, compact in items
    )


def _wires(side):
    # Switch orientation with the diagram at narrow widths. Anchor each line
    # to the middle of one of the three equal rows (or columns on mobile).
    return f'''<div class="arch-wires arch-wires-{side}" aria-hidden="true">
      <svg class="arch-horizontal" viewBox="0 0 120 300" preserveAspectRatio="none">
        <path d="M0 50H40Q56 50 56 66V70Q56 86 72 86H120 M0 150H120 M0 250H40Q56 250 56 234V198Q56 182 72 182H120"/>
      </svg>
      <svg class="arch-vertical" viewBox="0 0 300 54" preserveAspectRatio="none">
        <path d="M50 0V10Q50 24 64 24H80Q94 24 94 38V54 M150 0V54 M250 0V10Q250 24 236 24H220Q206 24 206 38V54"/>
      </svg>
      <i></i><i></i><i></i>
    </div>'''


def architecture(lang, *, primary=False):
    c = COPY[lang]
    level = 'h1' if primary else 'h2'
    label = ('工作原理' if lang == 'zh' else 'How it works') if primary else c['label']
    return f'''<section class="wrap architecture" id="architecture" aria-labelledby="arch-title">
      <div class="arch-heading">
        <p class="arch-kicker">{label}</p>
        <{level} id="arch-title">{c['how_title' if primary else 'title']}</{level}>
        <p class="arch-intro">{c['how_intro' if primary else 'intro']}</p>
        <a class="arch-download" href="/assets/harnessloop-architecture-{lang}.png" download>
          <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/></svg>
          {c['download']}<span class="sr-only"> (PNG)</span>
        </a>
      </div>
      <figure class="arch-figure" aria-labelledby="arch-title">
        <div class="arch-map">
          <p class="arch-label arch-sources" id="arch-sources">{c['sources']}</p>
          <ul class="arch-ports arch-inputs" aria-labelledby="arch-sources">{_ports(c['inputs'])}</ul>
          {_wires('in')}
          <p class="arch-label arch-location">{c['computer']}</p>
          <div class="arch-device">
            <img src="/assets/workstation.webp" width="940" height="753" alt="" loading="{'eager' if primary else 'lazy'}" decoding="async">
            <div class="arch-screen">
              <span class="arch-brand"><span class="arch-mark" aria-hidden="true"></span>HarnessLoop</span>
              <strong>{c['assistant']}</strong>
              <span class="arch-tasks-line">{c['tasks']}</span>
              <span class="arch-runtimes">DeepSeek Harness <span>{c['or']}</span> Codex</span>
            </div>
          </div>
          {_wires('out')}
          <p class="arch-label arch-results" id="arch-results">{c['results']}</p>
          <ul class="arch-ports arch-outputs" aria-labelledby="arch-results">{_ports(c['outputs'])}</ul>
        </div>
        <figcaption>
          <strong><svg viewBox="0 0 24 24" width="23" height="23" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M12 2 4 5v6q0 7 8 11 8-4 8-11V5Z"/><path d="m8.7 11.8 2.2 2.2 4.7-5"/></svg>{c['approval']}</strong>
          <span>{c['scope']}</span>
        </figcaption>
      </figure>
    </section>'''
