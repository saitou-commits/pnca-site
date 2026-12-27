(() => {
  'use strict';
  const $ = sel => document.querySelector(sel);
  const all = sel => Array.from(document.querySelectorAll(sel));
  const params = new URLSearchParams(location.search);
  const channels = new Map([['x_organic_social','X投稿'],['instagram_organic_social','Instagram投稿'],['tiktok_organic_social','TikTok投稿'],['x_paid_social','X広告'],['instagram_paid_social','Instagram広告'],['store_qr','店頭QR']]);
  const channel = channels.get(params.get('utm_source')+'_'+params.get('utm_medium')) || document.body.dataset.source;
  const tabs = all('.tabs a');
  const panels = all('.member');
  function showMember() {
    const choice = Math.max(0,tabs.findIndex(t => t.hash === location.hash));
    panels.forEach((el,i) => {
      el.hidden = i !== choice;
      if (i === choice) tabs[i].setAttribute('aria-current','true');
      else tabs[i].removeAttribute('aria-current');
    });
  }
  tabs.forEach(tab => tab.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    history.replaceState(null,'',tab.hash);
    showMember();
  }));
  showMember();
  window.addEventListener('hashchange',showMember);
  const event = (action,key) => {
    (window.dataLayer = window.dataLayer || []).push({event:'milk_contact',action,origin:channel,cardOrMember:key});
  };
  const dialog = $('#consult');
  const text = $('#text');
  const copy = $('#copy');
  const status = $('#copied');
  const talk = $('#talk');
  let current = '';
  function openDialog(key,body) {
    current = key;
    const value = 'M!LK買取｜'+body+'（'+channel+'）';
    event('choose',key);
    text.textContent = value;
    talk.href = 'https://line.me/R/oaMessage/%40259wztqd/?' + encodeURIComponent(value);
    status.textContent = '';
    if (typeof dialog.showModal === 'function') dialog.showModal();
    else { dialog.setAttribute('open',''); dialog.scrollIntoView(); }
    dialog.scrollTop = 0;
  }
  $('#close').addEventListener('click', () => typeof dialog.close === 'function' ? dialog.close() : dialog.removeAttribute('open'));
  dialog.addEventListener('click', e => {
    const r = dialog.getBoundingClientRect();
    if (e.target === dialog && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) $('#close').click();
  });
  all('[data-request]').forEach(b => b.addEventListener('click', () => openDialog(b.dataset.key,b.dataset.request)));
  copy.addEventListener('click',async () => {
    try {
      await navigator.clipboard.writeText(text.textContent);
      status.textContent = 'コピーしました。トークに貼り付けてください。';
      event('copy',current);
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(text);
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = '選択した相談文をコピーしてください。';
    }
  });
  $('#friend').addEventListener('click',() => event('friend_link_click',current));
  talk.addEventListener('click',() => event('talk_open_click',current));
  const form = $('#bulk-form');
  if(form) {
    form.addEventListener('submit',e => {
      e.preventDefault();
      const store = $('#store').value;
      const amount = $('#amount').value;
      const dup = $('#repeat').value;
      const when = $('#day').value;
      const place = store ? store+'で' : '';
      const date = when ? when.replace(/^(\d{4})-(\d{2})-(\d{2})$/,'$1年$2月$3日')+'に' : '';
      const cards = amount ? 'トレカ約'+amount+'枚を' : 'トレカを';
      const items = Array.from(form.querySelectorAll('[type=checkbox]:checked')).map(i => i.value);
      const extra = items.length ? items.join('と')+'も対象か教えてください。' : '';
      openDialog('bulk',date+place+cards+'店頭で売りたいです。'+(dup ? dup+'。' : '')+extra+'受付時間と持ち物を教えてください。');
    });
    const localDay = () => new Date(Date.now()+9*3600*1000).toISOString().slice(0,10);
    $('#day').min = localDay();
    $('#day').addEventListener('focus',() => $('#day').min = localDay());
    const closure = document.getElementById('date-hint');
    const checkDate = () => {
      const d = $('#day').value;
      const store = $('#store').value;
      const closed = (store === '渋谷店' && d >= '2026-12-31' && d <= '2027-01-03') || (store === '新大久保店' && d >= '2026-12-29' && d <= '2027-01-02') || (!store && d >= '2026-12-31' && d <= '2027-01-02');
      closure.hidden = !closed;
      closure.textContent = (store ? store+'は' : '両店舗とも')+'この日はお休みです。別の日を選ぶか、日付を空欄にしてください。';
      $('#day').setCustomValidity(closed ? closure.textContent : '');
    };
    form.addEventListener('input',checkDate);
    form.addEventListener('change',checkDate);
    checkDate();
  }
  all('[data-until]').forEach(el => {
    if (Date.now() >= Date.parse(el.dataset.until)) el.hidden = true;
  });
  all('[data-interactive]').forEach(el => el.hidden = false);
})();
