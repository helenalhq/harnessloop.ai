(() => {
  for (const widget of document.querySelectorAll('[data-freight-walk]')) {
    const group = widget.querySelector('[data-freight-controls]');
    const buttons = [...group.querySelectorAll('button')];
    const steps = [...widget.querySelectorAll('[data-freight-active]')];
    if (!steps.length || buttons.length !== steps.length) continue;
    function select(index) {
      const active = new Set(steps[index].dataset.freightActive.split(','));
      steps.forEach((step, n) => { step.hidden = n !== index; });
      buttons.forEach((button, n) => button.setAttribute('aria-pressed', String(n === index)));
      widget.querySelectorAll('[data-freight-node], [data-wire]').forEach(node =>
        node.classList.toggle('is-active', active.has(node.dataset.freightNode ?? node.dataset.wire)));
    }
    buttons.forEach((button, index) => button.addEventListener('click', () => select(index)));
    select(0);
    group.hidden = false;
  }
})();
