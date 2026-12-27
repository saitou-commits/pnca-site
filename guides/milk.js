(() => {
  'use strict';
  const $ = sel => document.querySelector(sel);
  const all = sel => Array.from(document.querySelectorAll(sel));
  const params = new URLSearchParams(location.search);
  const channels = new Map([['x_organic_social','X投稿'],['instagram_organic_social','Instagram投稿'],['tiktok_organic_social','TikTok投稿'],['x_paid_social','X広告'],['instagram_paid_social','Instagram広告'],['store_qr','店頭QR']]);
  const guideSource = params.get('via') === 'milk-guide' && !$('.frame.article');
  const channel = channels.get(params.get('utm_source')+'_'+params.get('utm_medium')) || (guideSource ? '記事から買取価格ページ' : document.body.dataset.source);
  const tabs = all('.tabs a');
  const panels = all('.member');
  function showMember() {
    const target = document.getElementById(location.hash.slice(1));
    const member = target && target.closest('.member');
    if (!member && tabs.some(t => t.hasAttribute('aria-current'))) return;
    const choice = Math.max(0,panels.indexOf(member));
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
  const findCard = () => {
    showMember();
    const target = document.getElementById(location.hash.slice(1));
    if (target && target.closest('.member')) target.scrollIntoView({block:'start'});
  };
  window.addEventListener('hashchange',findCard);
  document.addEventListener('DOMContentLoaded',findCard,{once:true});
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
  if (form) {
    const shop = $('#store'), total = $('#amount'), repeated = $('#repeat'), day = $('#day');
    const localDay = () => new Date(Date.now()+9*3600*1000).toISOString().slice(0,10);
    const hint = $('#date-hint');
    const subgroup = $('#copies'), entry = $('#copies-entry'), copyHint = $('#copies-hint');
    // Older HTML can still be cached when the shared script changes.
    function checkCopies() {
      const single = Number(total.value) === 1;
      if (single) repeated.value = '';
      repeated.disabled = single;
      if (!subgroup) return;
      const askCount = !single && repeated.value === '同じ柄が複数あります';
      entry.hidden = !askCount;
      subgroup.disabled = !askCount;
      subgroup.max = total.value || '99999';
      const n = Number(subgroup.value);
      const invalid = askCount && !!subgroup.value && (!Number.isInteger(n) || n<2 || n>Number(subgroup.max));
      copyHint.hidden = !invalid;
      subgroup.setCustomValidity(invalid ? copyHint.textContent : '');
      subgroup.setAttribute('aria-invalid', String(invalid));
    }
    function checkDate() {
      day.min = localDay();
      const d = day.value;
      const closeShibuya = d >= '2026-12-31' && d <= '2027-01-03';
      const closeOkubo = d >= '2026-12-29' && d <= '2027-01-02';
      const both = closeOkubo && closeShibuya;
      const closed = both || (shop.value === '渋谷店' && closeShibuya) || (shop.value === '新大久保店' && closeOkubo);
      const warn = !shop.value && (closeShibuya || closeOkubo);
      const reason = (both ? '両店舗とも' : (closeShibuya ? '渋谷店' : '新大久保店')+'は')+'この日はお休みです。';
      let note = '';
      if (d && d < day.min) note = '来店希望日は今日以降でお選びください。';
      else if (closed) note = reason+'別の日を選ぶか、日付を空欄にしてください。';
      else if (warn) note = reason+(closeOkubo ? '渋谷店' : '新大久保店')+'の受付状況をLINEでご確認ください。';
      hint.hidden = !note;
      hint.textContent = note;
      hint.classList.toggle('info',!!note && !closed && !!warn && d >= day.min);
      day.setCustomValidity((closed || (d && d < day.min)) ? note : '');
      return warn && !both ? (closeOkubo ? '渋谷店' : '新大久保店') : '';
    }
    function checkFields() { checkCopies(); checkDate(); }
    for (const name of ['input','change','focusin']) form.addEventListener(name,checkFields);
    window.addEventListener('pageshow', checkFields);
    checkFields();
    form.addEventListener('submit', e => {
      e.preventDefault();
      checkCopies();
      const possible = checkDate();
      if (!form.reportValidity()) return;
      const n = total.valueAsNumber;
      const amount = n === 1 ? '1枚' : n ? n+'枚ほど' : '';
      const date = day.value ? day.value.split('-').map(Number).map((v,i)=>v+['年','月','日'][i]).join('')+'に' : '';
      const store = shop.value || possible;
      const place = store ? store+'へ' : '店頭へ';
      const copies = subgroup && !subgroup.disabled ? subgroup.valueAsNumber : 0;
      const dup = copies ? (n && n===copies ? 'すべて同じ柄です。' : 'そのうち同じ柄が'+copies+'枚あります。') : repeated.value ? repeated.value+'。' : '';
      const goods = Array.from(form.querySelectorAll('[type=checkbox]:checked')).map(i => i.value);
      const extra = goods.length ? goods.join('と')+'も買取対象ですか？ ' : '';
      const prefix = possible ? '希望日は'+date.slice(0,-1)+'です。'+possible+'で' : date+place;
      const main = possible ? 'トレカを'+amount+'買い取ってもらえるか相談したいです。' : 'トレカを'+amount+'持ち込みたいです。';
      openDialog('bulk',prefix+main+dup+extra+'受付時間と持ち物を教えてください。');
    });
  }
  all('[data-until]').forEach(el => {
    if (Date.now() >= Date.parse(el.dataset.until)) el.hidden = true;
  });
  all('[data-interactive]').forEach(el => el.hidden = false);
})();

/* PNCA LINE | links use a fixed allowlist. The browser cannot confirm a new friend. */
(() => {
  'use strict';
  const $ = selector => document.querySelector(selector);
  const hero = $('.hero');
  const links = $('.hero .actions');
  const friend = $('#friend');
  if (!hero || !links || !friend || $('.ln-block')) return;
  const style = document.createElement('style');
  style.textContent = "/* PNCA / LINE contact */\n.hero .ln-block{display:flex;align-items:center;justify-content:space-between;gap:24px;margin-top:14px}\n.ln-copy{flex:1;min-width:0}\n.ln-copy .ln-title{font-weight:800;font-size:clamp(16px,2vw,20px);line-height:1.5}\n.ln-title b{color:#006d3b}\n.ln-instruction{font-size:14px;line-height:1.7;margin-top:4px;max-width:42em}\n.ln-steps{display:flex;align-items:center;gap:12px 24px;flex-wrap:wrap;margin-top:13px}\n.ln-steps .ln-join,.ln-bar .ln-join{display:flex;align-items:center;justify-content:center;gap:10px;text-decoration:none;font-weight:800;letter-spacing:.02em;background:#007c45;color:white;border-radius:12px;min-height:54px;padding:10px 22px;font-size:17px;line-height:1.45;box-shadow:0 3px 0 #005f36}\n.ln-steps .ln-join{min-width:min(100%,280px)}\n.ln-join:hover,.ln-bar .ln-join:hover{background:#00633a}\n.ln-join svg{flex:none;width:25px;height:25px}\n.ln-existing{color:#005b38;line-height:1.5;display:inline-flex;align-items:center;font-weight:700;text-underline-offset:4px;min-height:44px;padding:6px 0;font-size:14px}\n.ln-code{padding:4px 6px 8px;border-radius:15px;flex:none;background:white;text-align:center;align-self:center}\n.ln-code img{display:block;width:153px;height:153px;image-rendering:pixelated}\n.ln-code figcaption{font-size:12px;font-weight:700;color:#20523c;line-height:1.4}\n.ln-help{font-size:13px;color:#504863;line-height:1.6;margin:9px 0 0}\n.ln-help summary{cursor:pointer;display:list-item;text-decoration:underline;text-underline-offset:3px}\n.ln-help p{padding:7px 0 0;max-width:46em}\n.hero .ln-extras{margin-top:10px;gap:8px 20px;flex-wrap:wrap}\n.hero .ln-extras .near{padding:4px 0;font-size:14px;line-height:1.6}\n.ln-extras button{text-decoration:underline;text-underline-offset:4px;color:var(--purple)}\n.hero .ln-stamp{font-size:12px;margin-top:5px}\n.ln-bar{position:fixed;bottom:0;left:0;right:0;padding:9px 16px calc(9px + env(safe-area-inset-bottom,0px));z-index:12;background:#fffffff7;border-top:1px solid #e0e6e4;box-shadow:0 -5px 14px #29193809}\n.ln-bar .ln-row{margin:auto;display:flex;justify-content:center;align-items:center;gap:12px 28px;max-width:880px}\n.ln-bar .ln-info{font-size:14px;line-height:1.4;color:#21392f}\n.ln-bar .ln-join{min-height:46px;padding:9px 22px;font-size:16px;border-radius:10px;box-shadow:none}\n.ln-bar .ln-existing{white-space:nowrap}\nbody:has(dialog[open]) .ln-bar,body:has(#bulk-form:focus-within) .ln-bar{display:none}\nbody.ln-page{padding-bottom:calc(76px + env(safe-area-inset-bottom,0px))}\nhtml:has(body.ln-page){scroll-padding-bottom:92px}\n.ln-page dialog .qr img{width:136px;height:136px;flex:none;image-rendering:pixelated}\n.ln-page .msg{margin:12px 0}\n.ln-page #copy{background:none;text-decoration:underline;text-underline-offset:3px;width:auto;padding:1px 0 7px;font-size:13px}\n.ln-page #copied:empty{display:none}\n.ln-page #friend{margin-top:8px}\n.ln-page #talk{margin:9px 0}\n@media(max-width:760px){\n .ln-code,.ln-bar .ln-info{display:none}\n .ln-bar .ln-row{max-width:520px;gap:14px;justify-content:space-between}\n .ln-bar .ln-join{flex:1;gap:7px;padding:9px 5px;font-size:15px}\n .ln-bar .ln-existing{font-size:13px}\n .ln-bar .ln-join svg{width:21px;height:21px}\n .ln-steps{display:block;margin-top:11px}\n .ln-steps .ln-join{width:100%;min-height:52px;padding:9px;font-size:17px}\n .ln-steps .ln-existing{display:flex;justify-content:center;margin-top:3px;font-size:14px}\n .hero .ln-extras{margin-top:0;justify-content:space-between;gap:6px 12px}\n .hero .ln-extras .near{font-size:13px}\n .hero .ln-block{margin-top:11px}\n .ln-steps .ln-join svg{width:24px;height:24px}\n .hero .ln-help{margin-top:4px}\n .ln-article .ln-title{font-size:16px}\n}\n@media(max-width:360px){\n .ln-bar{padding-inline:10px}\n .ln-bar .ln-join{font-size:14px}\n .ln-instruction{font-size:13px}\n .ln-bar .ln-row{gap:8px}\n .ln-steps .ln-join{font-size:16px}\n .hero .ln-extras .near{font-size:12px}\n}\n@media print{.ln-bar{display:none}.ln-code{display:block}}";
  document.head.appendChild(style);
  const article = !!$('.frame.article');
  const params = new URLSearchParams(location.search);
  const campaign = params.get('utm_source') + '_' + params.get('utm_medium');
  const sources = new Map([['x_organic_social',3],['instagram_organic_social',4],
    ['tiktok_organic_social',5],['x_paid_social',15],['instagram_paid_social',16]]);
  const source = sources.get(campaign) || (article || params.get('via') === 'milk-guide' ? 8 : 6);
  const routes = {"3":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=TCqj7n&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC00lEQVR42u3bQW7rMAxF0ex/0+20KGy+S1li0uJmUhQ/tnUKyKIe9V9f/+DzEiFChAgRIkSIECFCxEcgXsWHfOfqmp/XloP5dU0ahwgRU4i7B9xhr75z9f2rwV39e2ccIkRMIe4m593gqolaDSjdl7wkRIj4BMTlzYoH/r5vmuwiRPwlxN2EvSsSK0iFFSHikxAE1wVVkNVCVISICQTZ9E/8PJZ2iBDRQJCAqwq7qj8GfWEcT8VFiGj2J7qDuAuCyYQlG6y4MIoQMYCoirS7gdCgjbwA0uZIhIgpBHlItcHpBAhVQEACaxEiJhBoIj1cEDuLYPoDiRAxgagOiqSGYSroquurIK5dAIoQcQjRGRRtNKbGfHfxEyHiJKIq3Gixlw5vdRo0SxNbhIiNCFJwkZt3wq8UNC+/nUSI2LxOkEmOH1QUep3GvQgR0wiy8HQWwtUDvilkEyFiEpGKtlTwkc1NasyQg5MiREwgUjOwM2h6OIW+WNqNRxEiNiBSUVZNvk7zMl3/OCgQIeIAojOx6Sc1XNLmabl7KkLEQ0SnqUKaLDQUWGrQiBBxGEGaKN2DKalwTM34MtgTIWIIkSYgmfgrgVgKDUSImER0N/npoCOduPSAiwgR0wi6wJFFKIVi9OBwvLcIEYcRKUSrNjKdBZKEdAQiQsQEgoTHnXCYBszVPZfDMxEiHiJI0Ucg3cO7RwtAESIeIKoHVL93/lMTaa6kzZcIEdMIetCKBF5PXxZlcCdCxCCCHmonB9XJy4A08kWImETQEGzlMG4HSsIJESImEGliVcFaChvSQkaQrVRchIhNCFKo0YUqYdPm53EBKELEJkQ10ejmhxzspcXhUiouQsQQgiyGVZBMCr4tnSIRIt6A6CySaVFMRejSiQIRIjYhnjbTafiVFrMjmyIRIjYGBeTgbhp0p7hcbjyKELEJ8Rc/IkSIECFChAgRIkSIeMvnG7llhbKig6KPAAAAAElFTkSuQmCC"},"4":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=s1ZAKG&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC20lEQVR42u3b227DIBRE0fz/T7evVWTmAgYn1c5LpCquWZbwgTn26+cffF4gQIAAAQIECBAgQID4CMRLfP7+5v33o+NHf7scjDhGHQ8CxG7E6ASjE179bvT9PkB3XDI+ECBOIK4m59Vg1ElGE3w0kZtxgADxaYiriS0L0sVxqhiCAPFNiNFgm4KmFpQgQHwiIsG1IHdjmFmIggBxAqEGefJ7W9oBAkSBsOGtmLAqRGtuGNtTcRAgyv5EO4hREJxMWBU4xEE0CBCbEe0J1CJPhc1qsG5zBALEKYRafCUbnCZAUAGB2xyBAHEK0TQMZwtiUwTdBQIB4gRC/SPXMHQFUh2vgrjlBSAIEDchkkGpxokDJ8cvBcogQCwi1MJNhWcNrmnQTE1sECBuREQLrrAxn4ZfLmievjuBAHFznUg3+644qsndNu5BgDiNSArP6AagFoDqJpEEzfXdCQSIGxGucDXwpFmjQrsonAMBYiPCNQOTE6cBwcwFWWo8ggAxgUgCgeTlj6QZ0zzoO/2UDQgQi4hkc5JskJqGfvIwZH13AgHiZkSzCUo3RWlBrBs0IEBsRLjmePpihguV3ebLLRRBgDiJUJMtLY7JBUgCumShCALETkQS8iahWLp5SoslCBBPIZrGetNgTx86SV76AAHiNCKZhK4YNg8wpk17ECCeRCRN9SYcdhsr18SRjU8QIDYjkkZhEno1zfvtC0AQIBYQ6gSuqKXBV9JccZsvECBOI5JNiwsJkka7a0baCwICxEFE8jJGs4BLmy9NOAECxE5E25xPH8xKNlFJ2AwCxGmEm1iqCKYPQbqXPhSySsVBgLgJ0UxodQHcojLZ/CwvAEGAuAmRvvCRNmXSEDoNm0GA+CREUgxVkJYs+G7pFIEA8QCiKZKu8egWoctPFIAAsYBYbaan4dfsAzEgQJxEJIOYfdgx+Z9NSAACxG7EN35AgAABAgQIECBAgADxyOcXNrGlkoWjBNMAAAAASUVORK5CYII="},"5":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=3ou7RF&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC1ElEQVR42u3b0W7jMAxE0fz/T7dPBYrC4lwqMp1d3LwU22ZjHQMypaHy+voPXi8RIkSIECFChAgRIkR8BOJVvNJ7rv7287vfP5eDKT7nahwiREwhVhe4+nf3/X8HuPo8+rkiREwhyOS8mmjVYFcPiHSTqveJEPEpiBVgWZAu/h8tkCJEfDpiNdhOQbv6fXWzRIh4GkFwXVB6MOwsREWImECkIGDq521phwgRDUQMb4sJmwI2+sC4PRUXIaLZn+gOYhUEkwm7LGDw+iJETCCq5ko1kBQKVwFcBy9CxCSCXKTa4HQChCogSJsjESKmEFUTJTXeaUHsFMF0g0SImECkiUgWb+TwCQmhUdAmQsQAYtUEqQaVilcKkHeLnwgRdyKqwrfTPKFBcTXQ9sQWIeIggiy4SADcCb9S0Lz9dBIh4nCdoJMcXShsrujDQoSIaQQpPCTopWEC2SDFxagIETcjqkO7aXGWDvcmQOfgpAgRE4jUDKSH4FOBosEbukEiRNyISIsyupHvNtw7wZoIEZMIsjkhzfrUxCeN/O3GowgRhxHVQa3UlK82RSQU6AQEIkRMIHYO3e6EymnzlRaKIkRMIehmhTbndwIxsukSIWIakb6sQQ5tdSZuKpYiRDyFSIWJLspIKJZuAG3iixBxN2KnCU8biqRJnx4EIkQ8geh8SQMt0mDAnEK7rSaLCBFvIlKjkEK6h3ePLwBFiDiEqC5AmiydjVD1mWnzJULENIIetKJF8p2HRQURIWISQQ6s0MUgKYakkS9CxCSChmD0kDrd8NBmpAgR04g0sdIAUtOdfOmjukY7FRch4gCCLNRIczE13snm5+0FoAgRhxD0Cx9kEJ0QmobNIkR8EoJM3ipIJgu+Y50iESKGEZ0iuRNCk4a8CBETiHeb6TT8SsXslk2RCBEHg4LOZoi8jzRothqPIkQcQvyLLxEiRIgQIUKECBEiRDzy+gYn/kXySdkJ4gAAAABJRU5ErkJggg=="},"6":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=4zWjVh&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAACyklEQVR42u3bQW7DMAxE0dz/0u22KCzOjEQxafG9CVCktp4Bm9JQeX39g+MFAgQIECBAgAABAgSIj0C8iuPnd56+6/ytHExxnuocIEDcRqwusMKuBvH0/86NScYBAsQU4unhrE6eXngHDQLEJyMeT1Zc8Pd5naIJAsRfQawmY0+FT0EqLAgQn4RwcCmogpwUThAgbiOqQU5+Xks7QIAIEDK8LR7YVbGrHuI0YGtJxUGACPsT6SCq8DhZAKkXDAgQ70I4C5bV4KswYRUguEU1rtggQDQg0gW/Knpq0BVQBdggQEwgkkBstyAmRVDdIBAgJhDqQXQmb87mE+clYgVtIEAMIFaTwGpQqnipAHm3+IEAcRNRFTo3cK4GnjZoth5sECAaEc6EywmA3eBL3cCjtxMIEM11wpnUOReqJpVp4x4EiGmEMyAn6E02sjhBc/x2AgGiEaEGpBZQu+GBG6qBADGJUM1ApzloX9zAWjcIBIiLCDUpcxfyacM9CdZAgJhEOIsTNcAkYHM3Q8ZvJxAgmhDVBE41yVUA7YQCSUAAAsQEwmlC7mxMcRZPbtMFBIhJRLLQdx78nUDMWXSBADGFcIKCqsGimi/uA+1uHAYB4jYiXcTsNi7VCyRp5IMAcRuhTuJsUrQXNCKkcyAgQEwhVAMwCYfdgFmFdltNFhAgDhGqUehC0s277RNAECCaENUFnIcvWSBVRU4tvkCAmEYkG62cInnysqggIEBMItTJVgXKabqnzf3ljQUB4iIiCcHSgM15KTjFFgSISYTz4w21EcXdoKs2aLkhHAgQtxHORE01Ht1CqRY/xxNAECCaEM4PPqrP3RDaDZtBgPgkhFMMnSCtmvC1dYpAgBhGJEVSNR7VJPR4RwEIEAeI02a6G345TZr2RREIEI1BgbNxVw06mVxuNx5BgGhC/MUDBAgQIECAAAECBAgQbzm+AafrhbIN276nAAAAAElFTkSuQmCC"},"8":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=nMRu9t&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC0UlEQVR42u3b0W7rIBBFUf//T7evVRTm7CGAnWrn5epWScyyhBnOkOvnH7wuESJEiBAhQoQIESJEPAJxFa+/73l9L/l7HMzLZ9I4RIg4hRhdYHTBd+979/53gxt9jo5DhIhTiGrSjr50hKo+20GLEPFkRDXxKkxaHGcWThEi7kaMirHXSZ4Kx+rhIELE0xAE1wVVkNlCVISIE4hqkCf/3ZZ2iBDRQJCAqwq7qptBHxjbU3ERIpr9ie4gRkEwmbApYCA4ESJ2I6oirVoEadBGHgBpcyRCxCkEmdzVBqcTIFQBQdociRBxClFNpGph6yyInUUw3SARIk4gqoGmhiFtQKaFjzRuRIi4A0EGVTVO0vd0Pj8VKIsQ8SEiHT6pBp5CtCoorgbantgiRCxEkIKLBMCd8CttzKafTiJELF4n6CRPix4pKGnjXoSI0wiy8IwuQJr66UFCQzYRIk4iUmMlTXCyuUmNGXJwUoSIEwjSXCQHb0lAQIK3tAkTIWI3ghZ19GFAG5idYE2EiLsQ5JDI1XylhgvZUIkQcRJBUdX/K3gKBToBgQgRpxDdg4wzoXL67lQoihBxCtE5iEILvm4gRg5MihBxCkEWIRKKVZsn8nd6cFiEiN0IeqiXTPYUiqUbQJv4IkTsRnQuRAaZgjHayBch4k5E90dQpDk/08QhzUcRInYjSKOQBs+dw7vLC0ARIhYhqgvQgJg04lNzhRabIkScQnQOHlaLJSkASWjXOnkmQsQmxMwPomjTvdvcH944ESI2IrohWNr0kACONjpFiLgDkSYWWeRIIJbgneanCBG7EaRQo4dxqxtANj8fF4AiRCxCpGYj+VFUFTSkBY8clhQh4ikIshhWQRop+JZ1ikSIOIzoLJKp8ZiK0KlmvAgRixCfNtNp+JUWsy2bIhEiFgYFpNBLg+4Ul9ONRxEiFiG+8SVChAgRIkSIECFChIhbXr/vk0UBpH6bdwAAAABJRU5ErkJggg=="},"15":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=Hb7dnF&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAACyUlEQVR42u3b0U7DMBBE0f7/T8MTEqqyOzOuvQno5qVQ2jQnkrv2rHl9/YPjBQIECBAgQIAAAQIEiEcgXs3x/pr3n6/e//Pc78fyYi7O210HCBBTiOoDrn5feb66MQ4YBIi7EM7grC70apBfvebq/O51gADxNERZeMTz1Tmdv4EA8VRENRmrJoLVuav3gQDxRISDS0HOF0M6EQUBYgLRXeTk47G0AwSIACHD28UQLfnCOJ6KgwAR9ifSi6iCYGfAlgXM/HwQICYRKhCrBnYSNidFNW6ygACxAeF8SLfASQKELiBQiyMQIKYQSSC2WhCTIqhuEAgQEwhnw4mavDmbT5wQ2graQIAYQKimezcAu0LYBRCrxQ8EiJOIrtA5DcjkBjgNmqWBDQLERoQ14TIGrRt8qRv40bcTCBCb64Q72NRgVrikcQ8CxDTCKTxVIUyDYHeBpG4QCBCnEW7hUptM0vAgmWiCADGFcJqLKnS2P9zAdgsuECAmEGpS1g0+NUF0GpdOsAYCxF0INzhODtVwcRqdIEDcgUiaKk6TxQ0Flho0IEAMIdyNh87GFNWMcSeYIEDciVAD053wpYGYCg1AgJhEdAUnDcqSgetucAEBYhqRbDpJmuzuphO3OQMCxCQiCc3cZr2DU0EBCBB3I9QkLAmH1cKqm2yqBRgIEKcRTqPQgaSbd7dPAEGA2IRIggL3gtONkM7iCwSIaUS60aorjurLQhXRNrgDAWIQ4QTJXfM+2bCimvvljQUB4iBiJQRzJ3/OP3isNHlAgDiJUANLXYCz+Vc1+dWiCwSIaYRb1LrBrxqX7uLn4wkgCBCbEN1Acx67AesUPPcfUECAeALCKYZOkNZN+LZ0ikCAuAGRFMkkhHY3EIMAMYX4tJnuhl+qmB1ZFIEAsTEoSBuQ6nVqMrnceAQBYhPiLx4gQIAAAQIECBAgQIC45fgG8gQFQR2hPDcAAAAASUVORK5CYII="},"16":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=5WLRyw&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC1klEQVR42u3bUW7rMAwF0ex/0+/9ByHvUJbUtBj/tCjs2KeATIpkXv/+wPESIUKECBEiRIgQIULEVyBezfF+zvvvn67/dE75MB+u6Z5DhIhbiOoGFbY7//1ndW13fno+ESJuID4tzgrzBJo+t3oOESK+DVEGnubv1YNXAVKEiN+CqBbsJKBVLwQRIr4VQXBTEHkxTBNRESJuILqHvPnzWLVDhIgBghS4VopokxfG8aq4CBHD/sT0IapCMFmwZQCD9xch4gYiFbVSI4UUxMjn0YUvQsRJxGpDpNvspMYkLViPIrYIEZsQVYK3MyBOgiBp6osQcRrRDYqkhmFK6Lrru0Lc4wRQhIhNCNJkpw2VVEBeDX4iRJxEpOGTFAynQS0ljEsLW4SIjYjJUC5N+lYKxVveTiJEbI4TZJGnjUs3MJ9eFjjhFCHiIIIEnuoG3cImwXFSZBMh4iYiNVbIxj4FrdSYIYOTIkTcQJDm4vShR0OJcCBShIhbCFIQSMW0anOVhuhXNl8iRJxGkM1JGjAhA8Kkkb/ceBQhYjMibU5Wmiy0KLDUoBEh4iAiDSTSL2akonLafKVEUYSIW4jJRj81Z1JgnBToHgc7ESIeIsiAVdrsTxYuHXARIeI2ghSU6WJPRTE6OBw/W4SIw4hUNCNF48kAY3c/AhEh4hYiJWGT4nDaWHVFhbQBEyHiNCI1CmnRi4CuJYAiRDxAdDdIQW26EeqCHC1UiBBxC0E2LasFL7qA0aCLCBEXEWlhkcGTLtGbNPfLf6wIEQcR0yIYbbKQgS0SLEWIuI1IC4s0W+iAbhrQwi8XESIOI0iiRgNVBySbn8cJoAgRmxDdQus2PyRYkYBHv4AiQsQ3IEgw7AYSScK3pVMkQsQPICZBMgXFlISOC8oiRGxEPG2m0+IXDZZbs1gRIjYWCsjgLmlU0uRyufEoQsQmxG88RIgQIUKECBEiRIgQ8SPHf/A05VKfSlmcAAAAAElFTkSuQmCC"}};
  const target = routes[source].url;
  const qr = routes[source].png;
  const identify = !!$('.article #finder');
  const message = identify ? 'M!LK買取｜トレカの種類が分からないので、写真で相談したいです。（種類の見分け方）' : article ? 'M!LK買取｜トレカをまとめて売りたいです。' : 'M!LK買取｜全45柄の買取表をお願いします。';
  const existing = 'https://line.me/R/oaMessage/%40259wztqd/?' + encodeURIComponent(message);
  const glyph = '<svg viewBox="0 0 28 28" fill="none" aria-hidden="true"><path d="M13 23c-6-.4-10-4.2-10-9.5C3 8.2 7.8 4 14 4s11 4.2 11 9.5c0 5.6-5.4 9.5-12.4 12l.4-2.5Z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M10 13.5h8M14 9.5v8" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';
  const add = '<a href="'+target+'" class="ln-join" rel="noreferrer">'+glyph+'LINEで友だち追加 <span aria-hidden="true">↗</span></a>';
  const known = '<a class="ln-existing" href="'+existing+'" rel="noreferrer">';
  const intro = identify ?
    '<p class="ln-title">柄が分からないときは<b>LINEで写真相談</b></p><p class="ln-instruction">追加後に「M!LK買取」とお送りください。トレカの表と裏を写した写真を添えると、柄を確認しやすくなります。</p>' : article ?
    '<p class="ln-title">まとめて売る前に、<b>LINEで写真相談</b></p><p class="ln-instruction">追加後に「M!LK買取」とおよその枚数を送ってください。写真を添える場合は品物だけを写してください。</p>' :
    '<p class="ln-title"><b>全45柄の買取表</b>をLINEでお届け</p><p class="ln-instruction">友だち追加後に「M!LK買取」と送ってください。担当者が買取表を返信します。写真は不要です。</p>';
  const help = '<details class="ln-help"><summary>LINEが開かないとき</summary><p>このページをSafariやChromeで開き直してください。LINEのID検索で <b>@259wztqd</b>（PanchaPancha）を探して「M!LK買取」と送ることもできます。</p></details>';
  const panel = document.createElement('div');
  panel.className = 'ln-block' + (article ? ' ln-article' : '');
  panel.innerHTML = '<div class="ln-copy">'+intro+'<div class="ln-steps">'+add+known+'追加済みの方はトークへ ↗</a></div></div><figure class="ln-code"><img src="'+qr+'" alt="PNCA公式LINEの友だち追加用QRコード" width="153" height="153"><figcaption>スマホで読み取る</figcaption></figure>';
  const all = links.querySelector('button[data-key="all"]');
  if (all) {
    all.className = 'near';
    all.textContent = '相談文を用意する';
  }
  if (!article) {
    const lead = hero.querySelector('.lede');
    if (lead) lead.hidden = true;
    const note = hero.querySelector('p.note');
    if (note) {
      note.textContent = note.textContent.split('。')[0]+'。';
      note.classList.add('ln-stamp');
    }
  }
  links.classList.add('ln-extras');
  links.before(panel);
  links.insertAdjacentHTML('afterend', help);
  const bar = document.createElement('aside');
  bar.setAttribute('aria-label','PNCA公式LINE');
  bar.className = 'ln-bar';
  bar.hidden = true;
  bar.innerHTML = '<div class="ln-row"><b class="ln-info">'+(identify?'柄が分からないとき':article?'まとめ売りの写真相談':'全45柄の買取表')+'<br>「M!LK買取」と送信</b>'+add+known+'追加済みの方 ↗</a></div>';
  document.body.append(bar);
  document.body.classList.add('ln-page');
  const toggle = () => { bar.hidden = panel.getBoundingClientRect().bottom > 0; };
  if ('IntersectionObserver' in window) {
    const watch = new IntersectionObserver(toggle);
    watch.observe(panel);
  } else window.addEventListener('scroll',toggle,{passive:true});
  window.addEventListener('pageshow',toggle);
  window.addEventListener('resize',toggle);
  toggle();
  document.querySelectorAll('a[href^="https://liff.line.me/"]').forEach(a => {
    a.href = target;
    a.rel = 'noreferrer';
  });
  const dialogCode = $('#consult .qr img');
  if (dialogCode) dialogCode.src = qr;
  // Preserve an incoming campaign through guide navigation without passing arbitrary parameters.
  document.querySelectorAll('a[href*="milk-"]').forEach(a => {
    const u = new URL(a.href);
    if (u.origin !== location.origin || !/\/milk-[a-z-]+\.html$/.test(u.pathname)) return;
    if (sources.has(campaign)) {
      u.searchParams.set('utm_source',params.get('utm_source'));
      u.searchParams.set('utm_medium',params.get('utm_medium'));
    } else if (source === 8) u.searchParams.set('via','milk-guide');
    a.href = u.href;
  });
  // Clipboard permission is optional and never blocks the app launch.
  if (window.isSecureContext && navigator.clipboard && navigator.clipboard.writeText) {
    friend.textContent = '相談文をコピーして友だち追加 ↗';
    friend.addEventListener('click', () => {
      try { navigator.clipboard.writeText($('#text').textContent).catch(()=>{}); } catch {}
    });
  }
  if (friend.nextElementSibling) friend.nextElementSibling.textContent = '追加後はトークに貼り付けて送信してください。貼り付けられない場合は「M!LK買取」と送ってください。';
  const seen = (action,place) => (window.dataLayer=window.dataLayer||[]).push({event:'pnca_line',action,place,route:source});
  for (const [container,name] of [[panel,'hero'],[bar,'sticky']]) {
    container.querySelector('.ln-join').addEventListener('click',()=>seen('friend_link_click',name));
    container.querySelector('.ln-existing').addEventListener('click',()=>seen('talk_open_click',name));
  }
})();
