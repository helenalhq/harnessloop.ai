"""Public, synthetic walkthrough inspired by the plugin's workflow panel."""
from html import escape

COPY = {
    'zh': {
        'eyebrow': '交互演示 · 进口待办晨报',
        'title': '一封改期邮件，怎样变成一条可接手的待办？',
        'intro': '点任一步，看助手如何联系各个环节。示例为合成数据，不连接真实系统。',
        'labels': ('授权来源', '货代智能助手', '团队收到的结果'),
        'nodes': ('货运系统', '业务邮箱', '人工补核的码头信息', '归票、核对、留痕', '本地台账', 'Outlook / Teams', '运行负责人'),
        'steps': (
            ('采集', '先收集变化，不改原系统。', '读取获准的货运台账和改期邮件。需要查码头口径时，由负责人补核并提供依据。', (0, 1, 2)),
            ('核对', '同一票、同一个柜，再比对日期。', '邮件说免堆截止变了，但台账还没更新。助手保留两个来源，把冲突标为待核，不猜哪个日期对。', (0, 1, 3, 4)),
            ('冻结', '把当时知道的情况保存在晨报里。', '晨报保留待办、来源与未确认事项。后续有更正时生成新版本，原版仍可追溯。', (3, 4)),
            ('投递', '客服在原来工作的渠道收到晨报。', '按约定将晨报投递到 Outlook 或 Teams，记录已确认或结果未知。客服不必登录运行专机。', (3, 5)),
            ('接手', '有疑问，负责人带着依据处理。', '负责人在工作台看到待核项、原始依据和接手提示。涉及对客承诺、放货或改单，仍按团队规定处理。', (2, 4, 6)),
        ),
        'legend': '连线代表业务信息的流向，不等于所有系统都能直接接入。可连接的系统、权限和投递方式按项目确认。',
    },
    'en': {
        'eyebrow': 'INTERACTIVE WALKTHROUGH · IMPORT MORNING BRIEF',
        'title': 'How does a change email become an actionable follow-up?',
        'intro': 'Pick a step to see who does what. This walkthrough uses synthetic data and does not connect to live systems.',
        'labels': ('APPROVED INPUTS', 'FREIGHT ASSISTANT', 'OUTPUTS & OWNERS'),
        'nodes': ('Freight system', 'Operations inbox', 'Terminal details checked by staff', 'Group, cross-check and log', 'Local run log', 'Outlook / Teams', 'Operations lead'),
        'steps': (
            ('Collect', 'Read updates without changing source records.', 'Read approved shipment records and rescheduling emails. If terminal details need checking, the lead adds the supporting source.', (0, 1, 2)),
            ('Cross-check', 'Match the shipment and container, then compare dates.', 'An email reports a different last free day than the shipment record. Keep both sources and flag the conflict instead of guessing.', (0, 1, 3, 4)),
            ('Freeze', 'Save what was known when the brief was prepared.', 'Keep the follow-ups, sources and open questions together. A correction creates a new version without rewriting the old one.', (3, 4)),
            ('Deliver', 'Staff see the brief in the tools they already use.', 'Deliver via the agreed Outlook or Teams channel and record whether delivery was confirmed or is still unknown. Agents do not need access to the host computer.', (3, 5)),
            ('Hand off', 'The lead gets the exception and the evidence.', 'The workbench shows what needs checking, where it came from and who should act. Customer commitments, cargo release and record changes follow your team’s rules.', (2, 4, 6)),
        ),
        'legend': 'Connections show the flow of information, not a list of direct integrations. We agree on systems, permissions and delivery channels before setup.',
    },
}


def walkthrough(lang):
    c = COPY[lang]
    controls, panes = [], []
    for n, (label, title, body, active) in enumerate(c['steps']):
        controls.append(f'<button type="button" aria-controls="hl-freight-step-{n}" aria-pressed="false"><span>{n + 1:02}</span> {escape(label)}</button>')
        panes.append(f'<li id="hl-freight-step-{n}" data-freight-active="{",".join(map(str, active))}"><b>{escape(title)}</b><p>{escape(body)}</p></li>')
    nodes = []
    for start, end, label in zip((0, 3, 4), (3, 4, 7), c['labels']):
        cards = ''.join(f'<li data-freight-node="{n}">{escape(c["nodes"][n])}</li>' for n in range(start, end))
        nodes.append(f'<div><p>{escape(label)}</p><ul>{cards}</ul></div>')
    # SVG is decorative; the same relationships and steps are available as text.
    wiring = '<svg viewBox="0 0 1000 154" preserveAspectRatio="none" aria-hidden="true"><path data-wire="0" d="M280 39C400 39 397 87 500 87"/><path data-wire="1" d="M280 85H500"/><path data-wire="2" d="M280 131C402 131 398 87 500 87"/><path data-wire="4" d="M500 87C600 87 605 39 720 39"/><path data-wire="5" d="M500 87H720"/><path data-wire="6" d="M500 87C600 87 607 131 720 131"/></svg>'
    return f'''<section class="hl-freight-walk" data-freight-walk id="hl-freight-workflow" aria-labelledby="hl-freight-workflow-title">
    <p class="hl-kicker">{escape(c['eyebrow'])}</p>
    <h4 id="hl-freight-workflow-title">{escape(c['title'])}</h4><p>{escape(c['intro'])}</p>
    <div class="hl-freight-controls" data-freight-controls hidden>{''.join(controls)}</div>
    <div class="hl-freight-graph">{wiring}{''.join(nodes)}</div>
    <ol class="hl-freight-steps" aria-live="polite">{''.join(panes)}</ol>
    <p class="hl-freight-legend">{escape(c['legend'])}</p>
  </section>'''
