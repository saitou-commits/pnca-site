// PNCA web analytics. Only the production site may load Google's tag.
(() => {
  'use strict';
  if (location.origin !== 'https://pnca.co.jp' || window.__pncaAnalytics) return;
  window.__pncaAnalytics = true;
  const id = 'G-HBLXM2R819';
  const key = 'pnca-analytics-off';
  const disabled = 'ga-disable-' + id;
  const privacySignal = navigator.globalPrivacyControl === true || navigator.doNotTrack === '1';
  let optedOut = false;
  let storageOK = true;
  try { optedOut = localStorage.getItem(key) === '1'; }
  catch { storageOK = false; }
  const button = document.getElementById('analytics-toggle');
  const status = document.getElementById('analytics-status');
  if (button && status) {
    if (privacySignal || !storageOK) {
      status.textContent = 'ブラウザの設定によりアクセス解析を停止しています。';
    } else {
      button.hidden = false;
      button.style.removeProperty('display');
      button.textContent = optedOut ? 'このブラウザで解析を再開' : 'このブラウザで解析を停止';
      status.textContent = optedOut ? 'このブラウザでの解析は停止中です。' : '';
      button.addEventListener('click', () => {
        try {
          if (optedOut) localStorage.removeItem(key);
          else localStorage.setItem(key, '1');
        } catch {
          status.textContent = '設定を保存できませんでした。下記のブラウザ用アドオンもご利用いただけます。';
          return;
        }
        window[disabled] = !optedOut;
        location.reload();
      });
    }
  }
  if (privacySignal || !storageOK || optedOut || window[disabled]) return;
  window.addEventListener('storage', event => {
    if (event.key === key && event.newValue === '1') window[disabled] = true;
  });

  // Send only the static canonical URL, known campaign labels and referring origin.
  const canonical = document.querySelector('link[rel="canonical"]');
  if (!canonical) return;
  const url = new URL(canonical.href);
  if (url.origin !== location.origin) return;
  // Legacy corporate bookmarks redirect to business.html. Count only their destination.
  if (url.pathname === '/' &&
      /^#(?:service|works|about|contact|contact-form|f-(?:company|dept|name|kana|email2?|tel|msg))$/.test(location.hash)) return;
  url.search = url.hash = '';
  const params = new URLSearchParams(location.search);
  const source = params.get('utm_source');
  const medium = params.get('utm_medium');
  if (['x','instagram','tiktok','store','line','google','facebook','youtube','twitter'].includes(source)
      && ['social','organic_social','paid_social','qr','cpc','referral','organic','message'].includes(medium)) {
    url.searchParams.set('utm_source', source);
    url.searchParams.set('utm_medium', medium);
  }
  let referrer = '';
  if (document.referrer) {
    try {
      const ref = new URL(document.referrer);
      if (/^https?:$/.test(ref.protocol)) referrer = ref.origin + '/';
    } catch { /* Ignore invalid referrers. */ }
  }
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('consent', 'default', {
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied'
  });
  gtag('consent', 'default', {
    analytics_storage: 'denied',
    region: ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IS','IE','IT',
      'LV','LI','LT','LU','MT','NL','NO','PL','PT','RO','SK','SI','ES','SE','GB','CH']
  });
  // This Google-only container starts its destination on 'js'. Set safe fields first.
  gtag('set', {
    allow_google_signals: false,
    allow_ad_personalization_signals: false,
    page_location: url.href,
    page_referrer: referrer,
    page_title: document.title
  });
  gtag('js', new Date());
  const tag = document.createElement('script');
  tag.async = true;
  tag.referrerPolicy = 'no-referrer';
  tag.src = 'https://www.googletagmanager.com/gtm.js?id=' + id;
  document.head.appendChild(tag);
})();
