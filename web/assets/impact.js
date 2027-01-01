// Every case and source is already in the HTML. Enhance the index and its links.
(() => {
  'use strict';
  const options = document.querySelector('.case-options');
  const cases = [...document.querySelectorAll('.impact-case')];
  const buttons = [...options.querySelectorAll('button')];
  const language = document.querySelector('.language');
  const alternate = new URL(language.href).pathname;
  const en = document.documentElement.lang === 'en';
  const announcement = document.getElementById('filter-report');
  const section = document.getElementById('engagement');
  const recordAt = () => document.getElementById(location.hash.slice(1));
  const localize = () => {language.href = alternate + location.search + location.hash};
  function filter(topic) {
    if (!buttons.some(b => b.dataset.topic === topic)) topic = 'all';
    for (const b of buttons) b.setAttribute('aria-pressed', String(b.dataset.topic === topic));
    for (const c of cases) c.hidden = topic !== 'all' && c.dataset.topic !== topic;
    const n = cases.filter(c => !c.hidden).length;
    announcement.textContent = en ? n + ' cases shown' : '显示 ' + n + ' 条案例';
  }
  function reveal() {
    const target = recordAt();
    const u = new URL(location.href);
    const topic = u.searchParams.get('topic');
    if (target?.matches('.impact-case') && topic && topic !== target.dataset.topic) {
      u.searchParams.delete('topic');
      history.replaceState(null, '', u);
    }
    filter(u.searchParams.get('topic'));
    localize();
    if (!target) return;
    if (target.matches('.impact-case')) target.querySelector('details').open = true;
    else if (section.contains(target)) section.open = true;
    else return;
    requestAnimationFrame(() => target.scrollIntoView({block:'start'}));
  }
  for (const b of buttons) b.addEventListener('click', () => {
    const u = new URL(location.href);
    const topic = b.dataset.topic;
    if (topic === 'all') u.searchParams.delete('topic');
    else u.searchParams.set('topic', topic);
    u.hash = '';
    history.replaceState(null,'',u);
    filter(topic);
    localize();
  });
  for (const a of document.querySelectorAll('.imprint-labels a, .case-tools a[href^="#"]')) {
    a.addEventListener('click', () => {if (a.hash === location.hash) reveal()});
  }
  for (const button of document.querySelectorAll('.impact-case [data-copy]')) {
    if (!navigator.clipboard?.writeText) continue;
    button.hidden = false;
    const label = button.textContent;
    button.setAttribute('aria-live','polite');
    button.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(button.dataset.copy);
        button.textContent = en ? 'Link copied' : '已复制链接';
      } catch {
        button.textContent = en ? 'Use the permalink' : '请使用固定链接';
      }
      setTimeout(() => { button.textContent = label }, 2200);
    });
  }
  for (const c of cases) {
    const details = c.querySelector('details');
    details.querySelector('summary').addEventListener('click', () => {
      // Preserve a manually opened case on a language change without jumping the page.
      const u = new URL(location.href);
      if (!details.open) u.hash = c.id;
      else if (recordAt() === c) u.hash = '';
      else return;
      history.replaceState(null, '', u);
      localize();
    });
  }
  options.hidden = false;
  window.addEventListener('hashchange', reveal);
  reveal();

  // Printed copies include the evidence for each visible case.
  let previouslyClosed = [];
  window.addEventListener('beforeprint', () => {
    previouslyClosed = cases.filter(c => !c.hidden).map(c => c.querySelector('details')).filter(d => !d.open);
    for (const d of previouslyClosed) d.open = true;
  });
  window.addEventListener('afterprint', () => {
    for (const d of previouslyClosed) d.open = false;
  });
})();
