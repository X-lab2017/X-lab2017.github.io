// Intersect a research theme with the catalogue's own filter. Native deep links win.
(() => {
  'use strict';
  const picker = document.querySelector('[data-subjects]');
  if (!picker) return;
  const select = picker.querySelector('select');
  const reset = picker.querySelector('[data-clear]');
  const report = picker.querySelector('[data-matches]');
  const people = document.querySelector('[data-total]');
  const impact = document.getElementById('filter-report');
  const language = document.querySelector('.language');
  const rows = [...document.querySelectorAll('article[data-themes]')];
  const en = document.documentElement.lang === 'en';
  const buttons = 'button:is([data-level],[data-kind],[data-filter],[data-topic])';
  const matches = (row, theme) => !theme || row.dataset.themes.split(' ').includes(theme);
  function sync(url) {
    if (url.href !== location.href) history.replaceState(null, '', url);
    const alternate = new URL(language.href);
    alternate.search = url.search;
    alternate.hash = url.hash;
    language.href = alternate.href;
  }
  function refresh() {
    const url = new URL(location.href);
    const target = document.getElementById(url.hash.slice(1))?.closest('[data-themes]');
    select.value = url.searchParams.get('theme') || '';
    if (select.selectedIndex < 0 || (target && !matches(target, select.value))) {
      select.value = '';
      url.searchParams.delete('theme');
    }
    sync(url);
    const theme = select.value;
    for (const row of rows) row.classList.toggle('out-of-theme', !matches(row, theme));
    for (const link of picker.querySelectorAll('[data-about]')) link.hidden = theme !== link.dataset.about;
    const count = rows.filter(r => !r.hidden && matches(r, theme)).length;
    const empty = en ? 'No matches. Try a different filter.' : '没有匹配的记录，请调整筛选条件。';
    const total = en ? count + (count === 1 ? ' result' : ' results') : '共 ' + count + ' 条';
    report.textContent = !count ? empty : theme && !people && !impact ? total : '';
    reset.hidden = !theme && count === rows.length;
    if (people) people.textContent = count;
    if (impact) impact.textContent = en ? count + (count === 1 ? ' case shown' : ' cases shown') : '显示 ' + count + ' 条案例';
  }
  function change() {
    const url = new URL(location.href);
    if (select.value) url.searchParams.set('theme', select.value);
    else url.searchParams.delete('theme');
    if (url.hash !== '#paths' && url.hash !== '#cases') url.hash = '';
    sync(url);
    refresh();
  }
  reset.addEventListener('click', () => {
    document.querySelector('button:is([data-filter="all"],[data-kind="all"],[data-topic="all"],[data-level="all"])')?.click();
    select.value = '';
    change();
    select.focus({preventScroll:true});
  });
  select.addEventListener('change', change);
  document.addEventListener('click', e => {if (e.target.closest(buttons)) refresh()});
  window.addEventListener('hashchange', refresh);
  window.addEventListener('pageshow', refresh);
  picker.hidden = false;
  refresh();
})();
