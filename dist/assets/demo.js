'use strict';
// A synthetic review session lives only in this document.
(() => {
  const copy = document.documentElement.lang === 'en' ? {
    source: 'Reply draft · BK-20431',
    approved: ['Human · Approved', 'Cleared the draft for sending in the simulation'],
    declined: ['Human · Declined', 'Marked the draft as declined'],
    edited: ['Human · Edited', 'Saved a revised reply draft'],
    approve: 'Approval simulated. Your decision is in the review history. No email was sent.',
    reject: 'Rejection recorded. The draft was set aside.',
    save: 'Revised draft saved in this page. It still needs your approval.',
    empty: 'Enter a reply before saving.',
    reset: 'Reset. The original draft and sample records are restored.'
  } : {
    source: '回复草稿 · BK-20431',
    approved: ['人工 · 批准', '模拟批准发送这封回复草稿'],
    declined: ['人工 · 拒绝', '草稿标记为不采用'],
    edited: ['人工 · 修改', '保存了修改后的回复草稿'],
    approve: '已模拟批准。你的决定已写入复核记录，演示不会发送邮件。',
    reject: '已记录拒绝。这封草稿已标记为不采用。',
    save: '已在本页保存修改后的草稿，仍待你审批。',
    empty: '请先填写回复内容。',
    reset: '已重置。已恢复原始草稿和示例记录。'
  };
  const byId = id => document.getElementById(id);
  const audit = byId('hl-demo-log');
  const notice = byId('hl-demo-notice');
  const draft = byId('draft-text');
  const original = draft.textContent;
  const editor = byId('draft-editor');
  const input = byId('draft-input');
  const actions = byId('draft-actions');
  const buttons = Object.fromEntries(Array.from(actions.querySelectorAll('[data-demo-action]'),
    button => [button.dataset.demoAction, button]));
  const seedCount = audit.rows.length;

  function record(decision) {
    const row = audit.insertRow();
    for (const value of [new Date().toLocaleTimeString('en-GB'), copy.source, ...decision]) {
      row.insertCell().textContent = value;
    }
  }
  function finishReview(decision, message) {
    record(decision);
    notice.textContent = message;
    for (const button of [buttons.approve, buttons.edit, buttons.reject]) button.disabled = true;
    document.querySelector('.hl-demo-exit .hl-demo-next').focus({preventScroll: true});
  }
  function edit(open) {
    editor.hidden = !open;
    draft.hidden = open;
    actions.hidden = open;
    if (open) {
      input.value = draft.textContent;
      input.setCustomValidity('');
      input.focus();
    } else {
      buttons.edit.focus();
    }
  }
  actions.hidden = false;
  buttons.approve.addEventListener('click', () => finishReview(copy.approved, copy.approve));
  buttons.reject.addEventListener('click', () => finishReview(copy.declined, copy.reject));
  buttons.edit.addEventListener('click', () => edit(true));
  byId('cancel-edit').addEventListener('click', () => edit(false));
  input.addEventListener('input', () => input.setCustomValidity(''));
  byId('save-draft').addEventListener('click', () => {
    const value = input.value.trim();
    input.setCustomValidity(value ? '' : copy.empty);
    if (!input.reportValidity()) return;
    if (value !== draft.textContent) {
      draft.textContent = value;
      record(copy.edited);
      notice.textContent = copy.save;
    }
    edit(false);
  });
  buttons.reset.addEventListener('click', () => {
    while (audit.rows.length > seedCount) audit.deleteRow(seedCount);
    draft.textContent = original;
    for (const button of Object.values(buttons)) button.disabled = false;
    notice.textContent = copy.reset;
  });
})();
