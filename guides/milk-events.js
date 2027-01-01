// Only fixed button names. The existing opt-out-aware site tag supplies the canonical page.
(() => {
  'use strict';
  const id = 'G-HBLXM2R819';
  if (typeof window.gtag !== 'function' || window['ga-disable-' + id]) return;
  document.addEventListener('click', event => {
    if (window['ga-disable-' + id]) return;
    const a = event.target.closest && event.target.closest('a[href]');
    if (!a || a.protocol !== 'https:') return;
    let name;
    if (a.hostname === 'liff.line.me' && a.pathname === '/2009863602-TvfXMgIf/landing') name=a.dataset.mailConsult==='chat'?'pnca_line_chat_click':'pnca_line_add_click';
    if (a.hostname === 'line.me' && a.pathname.startsWith('/R/ti/p/%40259wztqd')) name='pnca_line_add_click';
    if (a.hostname === 'line.me' && a.pathname.startsWith('/R/oaMessage/%40259wztqd')) name='pnca_line_chat_click';
    if (a.hostname === 'www.google.com' && a.pathname === '/maps/dir/') {
      const shop = a.closest('#shibuya-modi,#shin-okubo');
      if (shop) name=shop.id === 'shibuya-modi' ? 'pnca_map_shibuya_click' : 'pnca_map_okubo_click';
    }
    if (name) window.gtag('event',name,{send_to:id});
  }, true);
})();
