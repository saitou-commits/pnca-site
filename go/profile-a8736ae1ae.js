// Clicks measure intent only. New friends are counted by each L-Step route.
(() => {
  'use strict';
  const source = document.body.dataset.profile;
  const actions = new Set(['line','chat','milk_buy','milk_sell','shop','map_tokyo','map_osaka',
    'map_hiroshima','map_shibuya','stores','hours','stock_x','goods','sns','jobs','privacy','home']);
  if (!['ig','tt','x','ig-tokyo','ig-hiroshima'].includes(source) ||
      location.origin !== 'https://pnca.co.jp' || location.pathname !== '/go/' + source + '/') return;
  document.addEventListener('click', event => {
    const hit = event.target.closest('a[data-hit]')?.dataset.hit;
    if (!actions.has(hit) || !window.__pncaAnalytics || typeof window.gtag !== 'function' ||
        window['ga-disable-G-HBLXM2R819'] || navigator.doNotTrack === '1' ||
        navigator.globalPrivacyControl === true) return;
    try {
      if (localStorage.getItem('pnca-analytics-off') === '1') return;
      window.gtag('event', 'pnca_bio_' + hit, {bio_source:source});
    } catch { /* Navigation is independent of analytics. */ }
  });
})();
