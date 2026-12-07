(() => {
  for (const root of document.querySelectorAll('[data-case-showroom]')) {
    const selector = root.querySelector('[data-case-selector]');
    const buttons = [...selector.querySelectorAll('[data-case-open]')];
    const panels = [...root.querySelectorAll('[data-case-panel]')];
    const targets = buttons.map(button => panels.find(panel => panel.id === button.getAttribute('aria-controls')));
    if (!buttons.length || targets.some(panel => !panel) || new Set(targets).size !== panels.length) continue;
    function select(index) {
      buttons.forEach((button, n) => button.setAttribute('aria-pressed', String(n === index)));
      panels.forEach(panel => { panel.hidden = panel !== targets[index]; });
    }
    buttons.forEach((button, index) => button.addEventListener('click', () => select(index)));
    selector.addEventListener('keydown', e => {
      const index = buttons.indexOf(e.target);
      if (index < 0) return;
      const delta = {ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];
      if (!delta && e.key !== 'Home' && e.key !== 'End') return;
      e.preventDefault();
      const next = delta ? (index + delta + buttons.length) % buttons.length : e.key === 'Home' ? 0 : buttons.length - 1;
      select(next);
      buttons[next].focus();
    });
    select(0);
    selector.hidden = false;
  }
})();
