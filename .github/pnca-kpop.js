/* PNCA store guide. Selections and notes stay on this device. */
(() => {
  'use strict';
  const one = selector => document.querySelector(selector);
  const display = one('#memo');
  if (display) {
    const group = one('#group');
    const cap = one('#budget');
    const member = one('#member');
    const refresh = () => {
      const who = group.value + (member && member.value ? 'の' + member.value : '');
      display.textContent = who + 'のトレカを探しています。' +
        (cap.value ? '1枚' + cap.value + '円以内のものはありますか？' : '今、お店にありますか？');
    };
    [group,cap,member].filter(Boolean).forEach(el => el.addEventListener('change',refresh));
    refresh();
  }
  const sum = one('#sum');
  if (sum) {
    const fields = [...document.querySelectorAll('[data-price]')];
    const update = () => {
      const n = fields.reduce((v,f) => v + Number(f.value),0);
      sum.textContent = '¥' + n.toLocaleString('en-US');
    };
    fields.forEach(el => el.addEventListener('change',update));
    update();
  }
  const id = 'G-HBLXM2R819';
  if (typeof window.gtag !== 'function' || window['ga-disable-' + id]) return;
  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a[data-map]');
    if (!a || window['ga-disable-' + id] || a.origin !== 'https://www.google.com' ||
        a.pathname !== '/maps/dir/' || !['okubo','osaka'].includes(a.dataset.map)) return;
    window.gtag('event','pnca_map_' + a.dataset.map + '_click',{send_to:id});
  },true);
})();
