'use strict';

(() => {
  const practice = document.getElementById('practice');
  if (!practice) return;
  const en = document.documentElement.lang === 'en';
  const cases = Array.from(practice.querySelectorAll('.mail-case'));
  const result = practice.querySelector('.mail-result');
  const decisions = [];
  const yes = en ? 'Correct' : '判断正确';
  const no = en ? 'Review this match' : '再核对一下';

  function show(index) {
    cases.forEach((item, i) => { item.hidden = i !== index; });
    result.hidden = index < cases.length;
    const panel = cases[index] || result;
    panel.querySelector('h3').focus();
    panel.scrollIntoView({block: 'nearest'});
  }

  function recap() {
    const score = decisions.filter(Boolean).length;
    result.querySelector('h3').textContent = en ? score + ' of 3 correct' : '答对 ' + score + ' / 3 题';
    const list = result.querySelector('ol');
    list.replaceChildren();
    cases.forEach((item, i) => {
      const line = document.createElement('li');
      line.textContent = (decisions[i] ? yes : no) + ' · ' + item.querySelector('.mail-answer strong').textContent;
      list.append(line);
    });
  }

  cases.forEach((item, index) => {
    const choices = item.querySelector('.mail-choices');
    const key = item.querySelector('.mail-key');
    const answer = key.querySelector('.mail-answer');
    const verdict = document.createElement('span');
    const next = item.querySelector('.mail-next');
    const correct = Number(item.dataset.answer);
    const buttons = Array.from(choices.querySelectorAll('button'));
    answer.prepend(verdict);
    // Keep the native answer disclosure if the script cannot run.
    key.querySelector('summary').hidden = true;
    buttons.forEach((button, choice) => {
      button.addEventListener('click', () => {
        if (index !== decisions.length) return;
        const matched = choice === correct;
        decisions.push(matched);
        verdict.textContent = matched ? yes : no;
        answer.classList.toggle('review', !matched);
        button.classList.add('selected');
        buttons[correct].classList.add('correct');
        for (const b of buttons) b.disabled = true;
        key.open = true;
        next.hidden = false;
        answer.focus();
        next.scrollIntoView({block: 'nearest'});
        if (decisions.length === cases.length) {
          recap();
          document.dispatchEvent(new Event('hl-exercise-complete'));
        }
      });
    });
    next.addEventListener('click', () => show(index + 1));
  });

  function reset() {
    decisions.length = 0;
    cases.forEach((item, i) => {
      item.hidden = i !== 0;
      item.querySelector('.mail-key').open = false;
      item.querySelector('.mail-choices').hidden = false;
      item.querySelector('.mail-next').hidden = true;
      for (const b of item.querySelectorAll('.mail-choices button')) {
        b.disabled = false;
        b.classList.remove('selected', 'correct');
      }
    });
  }
  result.querySelector('button').addEventListener('click', () => {
    reset();
    show(0);
  });
  reset();
})();
