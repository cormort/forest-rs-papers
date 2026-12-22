(() => {
  const main = document.getElementById('main');
  if (!main) return;

  const badgeMap = [
    ['〔全文〕', '全文', 'badge-full'],
    ['〔摘要〕', '摘要', 'badge-abs'],
    ['〔二手〕', '二手', 'badge-sec'],
    ['〔書目〕', '僅書目', 'badge-brief'],
  ];

  // Upgrade ### paper headings + following <ol> into clean .paper-card elements
  const h3s = [...main.querySelectorAll('h3')];
  let fullCount = 0, absCount = 0, secCount = 0;

  for (const h3 of h3s) {
    const next = h3.nextElementSibling;
    const card = document.createElement('article');
    card.className = 'paper-card';

    // Replace 〔全文〕/〔摘要〕/〔二手〕 suffix with styled pill badge
    const text = h3.innerHTML;
    for (const [token, label, cls] of badgeMap) {
      if (text.includes(token)) {
        h3.innerHTML = text.replace(token, ` <span class="badge ${cls}">${label}</span>`);
        if (label === '全文') fullCount++;
        else if (label === '摘要') absCount++;
        else if (label === '二手') secCount++;
        break;
      }
    }

    h3.before(card);
    card.append(h3);
    if (next && next.tagName === 'OL') {
      card.append(next);
    }
  }

  // Style bibliography-only <ul> lists
  for (const h2 of main.querySelectorAll('h2')) {
    if (h2.textContent.includes('僅列書目')) {
      const ul = h2.nextElementSibling;
      if (ul && ul.tagName === 'UL') ul.classList.add('bib-list');
    }
  }

  // On index page, inject quick stats strip + sticky topic jump bar
  const h2s = [...main.querySelectorAll('h2')].filter(h => h.textContent.trim());
  const firstHr = main.querySelector('hr');
  if (h3s.length >= 10 && firstHr && h2s.length >= 3) {
    const stats = document.createElement('div');
    stats.className = 'stats-strip';
    stats.innerHTML = [
      [h3s.length, '篇結構化摘要'],
      [fullCount, '篇全文核對'],
      [absCount, '篇摘要核對'],
      [secCount, '篇二手轉述'],
    ].map(([num, label]) =>
      `<div class="stat-card"><span class="stat-num">${num}</span><span class="stat-label">${label}</span></div>`
    ).join('');

    const nav = document.createElement('nav');
    nav.className = 'topic-bar';
    nav.setAttribute('aria-label', '主題快速跳轉');
    for (const h2 of h2s) {
      if (!h2.id) {
        h2.id = 'sec-' + h2.textContent.trim().replace(/\s+/g, '-');
      }
      const short = h2.textContent
        .replace(/（僅列書目.*?）/, '')
        .replace('近 90 天其他新論文', '近 90 天新論文')
        .replace('近一年其他中文相關論文', '其他中文')
        .replace('Google Scholar 其他相關論文', 'Scholar 其他')
        .trim();
      const a = document.createElement('a');
      a.href = '#' + h2.id;
      a.textContent = short;
      nav.append(a);
    }

    firstHr.before(stats);
    firstHr.after(nav);
  }
})();
