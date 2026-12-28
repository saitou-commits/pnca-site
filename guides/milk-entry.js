/* PNCA public guide. Keep the choice of branch, search terms and counts on this device. */
(() => {
 'use strict';
 const params = new URLSearchParams(location.search);
 const approved = new Map([['x_organic_social',3],['instagram_organic_social',4],['tiktok_organic_social',5],['x_paid_social',15],['instagram_paid_social',16]]);
 const campaign = params.get('utm_source')+'_'+params.get('utm_medium');
 const routes = {"3":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=TCqj7n&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC00lEQVR42u3bQW7rMAxF0ex/0+20KGy+S1li0uJmUhQ/tnUKyKIe9V9f/+DzEiFChAgRIkSIECFCxEcgXsWHfOfqmp/XloP5dU0ahwgRU4i7B9xhr75z9f2rwV39e2ccIkRMIe4m593gqolaDSjdl7wkRIj4BMTlzYoH/r5vmuwiRPwlxN2EvSsSK0iFFSHikxAE1wVVkNVCVISICQTZ9E/8PJZ2iBDRQJCAqwq7qj8GfWEcT8VFiGj2J7qDuAuCyYQlG6y4MIoQMYCoirS7gdCgjbwA0uZIhIgpBHlItcHpBAhVQEACaxEiJhBoIj1cEDuLYPoDiRAxgagOiqSGYSroquurIK5dAIoQcQjRGRRtNKbGfHfxEyHiJKIq3Gixlw5vdRo0SxNbhIiNCFJwkZt3wq8UNC+/nUSI2LxOkEmOH1QUep3GvQgR0wiy8HQWwtUDvilkEyFiEpGKtlTwkc1NasyQg5MiREwgUjOwM2h6OIW+WNqNRxEiNiBSUVZNvk7zMl3/OCgQIeIAojOx6Sc1XNLmabl7KkLEQ0SnqUKaLDQUWGrQiBBxGEGaKN2DKalwTM34MtgTIWIIkSYgmfgrgVgKDUSImER0N/npoCOduPSAiwgR0wi6wJFFKIVi9OBwvLcIEYcRKUSrNjKdBZKEdAQiQsQEgoTHnXCYBszVPZfDMxEiHiJI0Ucg3cO7RwtAESIeIKoHVL93/lMTaa6kzZcIEdMIetCKBF5PXxZlcCdCxCCCHmonB9XJy4A08kWImETQEGzlMG4HSsIJESImEGliVcFaChvSQkaQrVRchIhNCFKo0YUqYdPm53EBKELEJkQ10ejmhxzspcXhUiouQsQQgiyGVZBMCr4tnSIRIt6A6CySaVFMRejSiQIRIjYhnjbTafiVFrMjmyIRIjYGBeTgbhp0p7hcbjyKELEJ8Rc/IkSIECFChAgRIkSIeMvnG7llhbKig6KPAAAAAElFTkSuQmCC"},"4":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=s1ZAKG&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC20lEQVR42u3b227DIBRE0fz/T7evVWTmAgYn1c5LpCquWZbwgTn26+cffF4gQIAAAQIECBAgQID4CMRLfP7+5v33o+NHf7scjDhGHQ8CxG7E6ASjE179bvT9PkB3XDI+ECBOIK4m59Vg1ElGE3w0kZtxgADxaYiriS0L0sVxqhiCAPFNiNFgm4KmFpQgQHwiIsG1IHdjmFmIggBxAqEGefJ7W9oBAkSBsOGtmLAqRGtuGNtTcRAgyv5EO4hREJxMWBU4xEE0CBCbEe0J1CJPhc1qsG5zBALEKYRafCUbnCZAUAGB2xyBAHEK0TQMZwtiUwTdBQIB4gRC/SPXMHQFUh2vgrjlBSAIEDchkkGpxokDJ8cvBcogQCwi1MJNhWcNrmnQTE1sECBuREQLrrAxn4ZfLmievjuBAHFznUg3+644qsndNu5BgDiNSArP6AagFoDqJpEEzfXdCQSIGxGucDXwpFmjQrsonAMBYiPCNQOTE6cBwcwFWWo8ggAxgUgCgeTlj6QZ0zzoO/2UDQgQi4hkc5JskJqGfvIwZH13AgHiZkSzCUo3RWlBrBs0IEBsRLjmePpihguV3ebLLRRBgDiJUJMtLY7JBUgCumShCALETkQS8iahWLp5SoslCBBPIZrGetNgTx86SV76AAHiNCKZhK4YNg8wpk17ECCeRCRN9SYcdhsr18SRjU8QIDYjkkZhEno1zfvtC0AQIBYQ6gSuqKXBV9JccZsvECBOI5JNiwsJkka7a0baCwICxEFE8jJGs4BLmy9NOAECxE5E25xPH8xKNlFJ2AwCxGmEm1iqCKYPQbqXPhSySsVBgLgJ0UxodQHcojLZ/CwvAEGAuAmRvvCRNmXSEDoNm0GA+CREUgxVkJYs+G7pFIEA8QCiKZKu8egWoctPFIAAsYBYbaan4dfsAzEgQJxEJIOYfdgx+Z9NSAACxG7EN35AgAABAgQIECBAgADxyOcXNrGlkoWjBNMAAAAASUVORK5CYII="},"5":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=3ou7RF&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC1ElEQVR42u3b0W7jMAxE0fz/T7dPBYrC4lwqMp1d3LwU22ZjHQMypaHy+voPXi8RIkSIECFChAgRIkR8BOJVvNJ7rv7287vfP5eDKT7nahwiREwhVhe4+nf3/X8HuPo8+rkiREwhyOS8mmjVYFcPiHSTqveJEPEpiBVgWZAu/h8tkCJEfDpiNdhOQbv6fXWzRIh4GkFwXVB6MOwsREWImECkIGDq521phwgRDUQMb4sJmwI2+sC4PRUXIaLZn+gOYhUEkwm7LGDw+iJETCCq5ko1kBQKVwFcBy9CxCSCXKTa4HQChCogSJsjESKmEFUTJTXeaUHsFMF0g0SImECkiUgWb+TwCQmhUdAmQsQAYtUEqQaVilcKkHeLnwgRdyKqwrfTPKFBcTXQ9sQWIeIggiy4SADcCb9S0Lz9dBIh4nCdoJMcXShsrujDQoSIaQQpPCTopWEC2SDFxagIETcjqkO7aXGWDvcmQOfgpAgRE4jUDKSH4FOBosEbukEiRNyISIsyupHvNtw7wZoIEZMIsjkhzfrUxCeN/O3GowgRhxHVQa3UlK82RSQU6AQEIkRMIHYO3e6EymnzlRaKIkRMIehmhTbndwIxsukSIWIakb6sQQ5tdSZuKpYiRDyFSIWJLspIKJZuAG3iixBxN2KnCU8biqRJnx4EIkQ8geh8SQMt0mDAnEK7rSaLCBFvIlKjkEK6h3ePLwBFiDiEqC5AmiydjVD1mWnzJULENIIetKJF8p2HRQURIWISQQ6s0MUgKYakkS9CxCSChmD0kDrd8NBmpAgR04g0sdIAUtOdfOmjukY7FRch4gCCLNRIczE13snm5+0FoAgRhxD0Cx9kEJ0QmobNIkR8EoJM3ipIJgu+Y50iESKGEZ0iuRNCk4a8CBETiHeb6TT8SsXslk2RCBEHg4LOZoi8jzRothqPIkQcQvyLLxEiRIgQIUKECBEiRDzy+gYn/kXySdkJ4gAAAABJRU5ErkJggg=="},"6":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=4zWjVh&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAACyklEQVR42u3bQW7DMAxE0dz/0u22KCzOjEQxafG9CVCktp4Bm9JQeX39g+MFAgQIECBAgAABAgSIj0C8iuPnd56+6/ytHExxnuocIEDcRqwusMKuBvH0/86NScYBAsQU4unhrE6eXngHDQLEJyMeT1Zc8Pd5naIJAsRfQawmY0+FT0EqLAgQn4RwcCmogpwUThAgbiOqQU5+Xks7QIAIEDK8LR7YVbGrHuI0YGtJxUGACPsT6SCq8DhZAKkXDAgQ70I4C5bV4KswYRUguEU1rtggQDQg0gW/Knpq0BVQBdggQEwgkkBstyAmRVDdIBAgJhDqQXQmb87mE+clYgVtIEAMIFaTwGpQqnipAHm3+IEAcRNRFTo3cK4GnjZoth5sECAaEc6EywmA3eBL3cCjtxMIEM11wpnUOReqJpVp4x4EiGmEMyAn6E02sjhBc/x2AgGiEaEGpBZQu+GBG6qBADGJUM1ApzloX9zAWjcIBIiLCDUpcxfyacM9CdZAgJhEOIsTNcAkYHM3Q8ZvJxAgmhDVBE41yVUA7YQCSUAAAsQEwmlC7mxMcRZPbtMFBIhJRLLQdx78nUDMWXSBADGFcIKCqsGimi/uA+1uHAYB4jYiXcTsNi7VCyRp5IMAcRuhTuJsUrQXNCKkcyAgQEwhVAMwCYfdgFmFdltNFhAgDhGqUehC0s277RNAECCaENUFnIcvWSBVRU4tvkCAmEYkG62cInnysqggIEBMItTJVgXKabqnzf3ljQUB4iIiCcHSgM15KTjFFgSISYTz4w21EcXdoKs2aLkhHAgQtxHORE01Ht1CqRY/xxNAECCaEM4PPqrP3RDaDZtBgPgkhFMMnSCtmvC1dYpAgBhGJEVSNR7VJPR4RwEIEAeI02a6G345TZr2RREIEI1BgbNxVw06mVxuNx5BgGhC/MUDBAgQIECAAAECBAgQbzm+AafrhbIN276nAAAAAElFTkSuQmCC"},"8":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=nMRu9t&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC0UlEQVR42u3b0W7rIBBFUf//T7evVRTm7CGAnWrn5epWScyyhBnOkOvnH7wuESJEiBAhQoQIESJEPAJxFa+/73l9L/l7HMzLZ9I4RIg4hRhdYHTBd+979/53gxt9jo5DhIhTiGrSjr50hKo+20GLEPFkRDXxKkxaHGcWThEi7kaMirHXSZ4Kx+rhIELE0xAE1wVVkNlCVISIE4hqkCf/3ZZ2iBDRQJCAqwq7qptBHxjbU3ERIpr9ie4gRkEwmbApYCA4ESJ2I6oirVoEadBGHgBpcyRCxCkEmdzVBqcTIFQBQdociRBxClFNpGph6yyInUUw3SARIk4gqoGmhiFtQKaFjzRuRIi4A0EGVTVO0vd0Pj8VKIsQ8SEiHT6pBp5CtCoorgbantgiRCxEkIKLBMCd8CttzKafTiJELF4n6CRPix4pKGnjXoSI0wiy8IwuQJr66UFCQzYRIk4iUmMlTXCyuUmNGXJwUoSIEwjSXCQHb0lAQIK3tAkTIWI3ghZ19GFAG5idYE2EiLsQ5JDI1XylhgvZUIkQcRJBUdX/K3gKBToBgQgRpxDdg4wzoXL67lQoihBxCtE5iEILvm4gRg5MihBxCkEWIRKKVZsn8nd6cFiEiN0IeqiXTPYUiqUbQJv4IkTsRnQuRAaZgjHayBch4k5E90dQpDk/08QhzUcRInYjSKOQBs+dw7vLC0ARIhYhqgvQgJg04lNzhRabIkScQnQOHlaLJSkASWjXOnkmQsQmxMwPomjTvdvcH944ESI2IrohWNr0kACONjpFiLgDkSYWWeRIIJbgneanCBG7EaRQo4dxqxtANj8fF4AiRCxCpGYj+VFUFTSkBY8clhQh4ikIshhWQRop+JZ1ikSIOIzoLJKp8ZiK0KlmvAgRixCfNtNp+JUWsy2bIhEiFgYFpNBLg+4Ul9ONRxEiFiG+8SVChAgRIkSIECFChIhbXr/vk0UBpH6bdwAAAABJRU5ErkJggg=="},"15":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=Hb7dnF&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAACyUlEQVR42u3b0U7DMBBE0f7/T8MTEqqyOzOuvQno5qVQ2jQnkrv2rHl9/YPjBQIECBAgQIAAAQIEiEcgXs3x/pr3n6/e//Pc78fyYi7O210HCBBTiOoDrn5feb66MQ4YBIi7EM7grC70apBfvebq/O51gADxNERZeMTz1Tmdv4EA8VRENRmrJoLVuav3gQDxRISDS0HOF0M6EQUBYgLRXeTk47G0AwSIACHD28UQLfnCOJ6KgwAR9ifSi6iCYGfAlgXM/HwQICYRKhCrBnYSNidFNW6ygACxAeF8SLfASQKELiBQiyMQIKYQSSC2WhCTIqhuEAgQEwhnw4mavDmbT5wQ2graQIAYQKimezcAu0LYBRCrxQ8EiJOIrtA5DcjkBjgNmqWBDQLERoQ14TIGrRt8qRv40bcTCBCb64Q72NRgVrikcQ8CxDTCKTxVIUyDYHeBpG4QCBCnEW7hUptM0vAgmWiCADGFcJqLKnS2P9zAdgsuECAmEGpS1g0+NUF0GpdOsAYCxF0INzhODtVwcRqdIEDcgUiaKk6TxQ0Flho0IEAMIdyNh87GFNWMcSeYIEDciVAD053wpYGYCg1AgJhEdAUnDcqSgetucAEBYhqRbDpJmuzuphO3OQMCxCQiCc3cZr2DU0EBCBB3I9QkLAmH1cKqm2yqBRgIEKcRTqPQgaSbd7dPAEGA2IRIggL3gtONkM7iCwSIaUS60aorjurLQhXRNrgDAWIQ4QTJXfM+2bCimvvljQUB4iBiJQRzJ3/OP3isNHlAgDiJUANLXYCz+Vc1+dWiCwSIaYRb1LrBrxqX7uLn4wkgCBCbEN1Acx67AesUPPcfUECAeALCKYZOkNZN+LZ0ikCAuAGRFMkkhHY3EIMAMYX4tJnuhl+qmB1ZFIEAsTEoSBuQ6nVqMrnceAQBYhPiLx4gQIAAAQIECBAgQIC45fgG8gQFQR2hPDcAAAAASUVORK5CYII="},"16":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=5WLRyw&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC1klEQVR42u3bUW7rMAwF0ex/0+/9ByHvUJbUtBj/tCjs2KeATIpkXv/+wPESIUKECBEiRIgQIULEVyBezfF+zvvvn67/dE75MB+u6Z5DhIhbiOoGFbY7//1ndW13fno+ESJuID4tzgrzBJo+t3oOESK+DVEGnubv1YNXAVKEiN+CqBbsJKBVLwQRIr4VQXBTEHkxTBNRESJuILqHvPnzWLVDhIgBghS4VopokxfG8aq4CBHD/sT0IapCMFmwZQCD9xch4gYiFbVSI4UUxMjn0YUvQsRJxGpDpNvspMYkLViPIrYIEZsQVYK3MyBOgiBp6osQcRrRDYqkhmFK6Lrru0Lc4wRQhIhNCNJkpw2VVEBeDX4iRJxEpOGTFAynQS0ljEsLW4SIjYjJUC5N+lYKxVveTiJEbI4TZJGnjUs3MJ9eFjjhFCHiIIIEnuoG3cImwXFSZBMh4iYiNVbIxj4FrdSYIYOTIkTcQJDm4vShR0OJcCBShIhbCFIQSMW0anOVhuhXNl8iRJxGkM1JGjAhA8Kkkb/ceBQhYjMibU5Wmiy0KLDUoBEh4iAiDSTSL2akonLafKVEUYSIW4jJRj81Z1JgnBToHgc7ESIeIsiAVdrsTxYuHXARIeI2ghSU6WJPRTE6OBw/W4SIw4hUNCNF48kAY3c/AhEh4hYiJWGT4nDaWHVFhbQBEyHiNCI1CmnRi4CuJYAiRDxAdDdIQW26EeqCHC1UiBBxC0E2LasFL7qA0aCLCBEXEWlhkcGTLtGbNPfLf6wIEQcR0yIYbbKQgS0SLEWIuI1IC4s0W+iAbhrQwi8XESIOI0iiRgNVBySbn8cJoAgRmxDdQus2PyRYkYBHv4AiQsQ3IEgw7AYSScK3pVMkQsQPICZBMgXFlISOC8oiRGxEPG2m0+IXDZZbs1gRIjYWCsjgLmlU0uRyufEoQsQmxG88RIgQIUKECBEiRIgQ8SPHf/A05VKfSlmcAAAAAElFTkSuQmCC"}};
 const defaultPath = Number(document.body.dataset.pnca) === 8 ? 8 : 6;
 const lp = location.pathname.endsWith('/milk-prices.html');
 const src = approved.get(campaign) || (lp && params.get('via')==='milk-guide' ? 8 : defaultPath);
 const route = routes[src];
 const refreshLinks = root => {
   root.querySelectorAll('[data-pnca-add], footer a[href]').forEach(el => {
     if (!el.hasAttribute('data-pnca-add') && el.href !== routes[6].url && el.href !== routes[8].url) return;
     // The delivery notice form is in the price-list welcome, not the article welcome.
     const mail = lp && src === 8 && el.closest('#mail-notice');
     el.href = (mail ? routes[6] : route).url;
     el.rel = 'noreferrer';
   });
   root.querySelectorAll('[data-pnca-qr]').forEach(el => {el.src=route.png});
   root.querySelectorAll('a[href*="milk-"]').forEach(el => {
     const url = new URL(el.href,location.href);
     if(url.origin!==location.origin || !/\/milk-[a-z0-9-]+\.html$/.test(url.pathname)) return;
     if(approved.has(campaign)){
       url.searchParams.set('utm_source',params.get('utm_source'));
       url.searchParams.set('utm_medium',params.get('utm_medium'));
     } else if(src===8 && url.pathname.endsWith('/milk-prices.html')) url.searchParams.set('via','milk-guide');
     el.href=url.href;
   });
 };
 refreshLinks(document);
 document.querySelectorAll('template[data-day]').forEach(t=>refreshLinks(t.content));
 document.querySelectorAll('[data-until]').forEach(el=>{if(Date.now()>=Date.parse(el.dataset.until))el.hidden=true});
 const bar=document.querySelector('.pc-dock'), spot=document.querySelector('.pc-pair'), end=document.querySelector('footer');
 if(bar && spot){
   const show=()=>{
     bar.hidden=spot.getBoundingClientRect().bottom>4 || (!!end && end.getBoundingClientRect().top<innerHeight) || !!(document.activeElement && /INPUT|TEXTAREA|SELECT/.test(document.activeElement.nodeName));
     document.body.classList.toggle('pc-pad',!bar.hidden);
   };
   let busy=false;
   const later=()=>{if(!busy){busy=true;requestAnimationFrame(()=>{busy=false;show()})}};
   ['scroll','resize','pageshow','focusin','focusout'].forEach(name=>window.addEventListener(name,later,{passive:true}));
   show();
 }
 document.querySelectorAll('[data-message]').forEach(button=>{
   button.setAttribute('aria-expanded','false');
   document.getElementById(button.getAttribute('aria-controls')).hidden=true;
   button.addEventListener('click',()=>{
     const panel=document.getElementById(button.getAttribute('aria-controls'));
     const group=button.closest('.pc-faq');
     if(!panel||!group)return;
     const wasOpen=button.getAttribute('aria-expanded')==='true';
     for(const b of group.querySelectorAll('[data-message]')){
       b.setAttribute('aria-expanded','false');
       document.getElementById(b.getAttribute('aria-controls')).hidden=true;
     }
     if(!wasOpen){
       panel.textContent=button.dataset.message;
       button.setAttribute('aria-expanded','true');panel.hidden=false;
     }
   });
 });
 document.querySelectorAll('[data-pc-search]').forEach(widget=>{
   const list=Array.from(widget.querySelectorAll('[data-match]')),summary=widget.querySelector('output'),field=widget.querySelector('input');
   if(!list.length || !field || !summary)return;
   const fmt=s=>s.normalize('NFKC').replaceAll('﨑','崎').replaceAll('曾','曽').toLowerCase().replace(/[\s‐‑\-－.]+/g,'');
   const refresh=()=>{
     const q=fmt(field.value);let n=0;
     for(const row of list){
       const ok=!q || fmt(row.dataset.match+row.textContent).includes(q);
       row.hidden=!ok;if(ok)n++;
     }
     summary.textContent=!q?'全'+list.length+'件':n?n+'件の候補':'一致する候補がありません。入力を短くするか、写真でご確認ください。';
   };
   widget.querySelector('button').addEventListener('click',()=>{field.value='';refresh();field.focus()});
   widget.querySelector('.pc-fields').hidden=false;
   field.addEventListener('input',refresh);refresh();
 });
})();

(()=>{
  'use strict';
  const $ = sel => document.querySelector(sel);
  const all = sel => Array.from(document.querySelectorAll(sel));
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

    const view=$('#local-count');
    const result=()=>{
      checkFields();
      const n=total.valueAsNumber;
      const k=subgroup && !subgroup.disabled ? subgroup.valueAsNumber : 0;
      const same=repeated.value==='同じ柄が複数あります';
      const extra=form.querySelectorAll('[type=checkbox]:checked').length;
      let line='おおよその枚数でも大丈夫です。';
      if(!total.validity.valid) line='合計は1〜99,999枚の整数で入力してください。';
      else if(subgroup && !subgroup.validity.valid) line='同じ柄の枚数をもう一度確認してください。';
      else if(n){
        line='トレカ '+n+'枚。';
        if(same&&k) line+=n===k?'すべて同じ柄です。':'同じ柄 '+k+'枚、残り '+(n-k)+'枚です。';
        if(same) line+='同じ柄は1枚を表にして、束の横に枚数を書いたメモを添えると伝わります。';
        else if(n>1) line+='数が多い場合は、何回かに分けて写せます。';
        else line+='表面の四隅まで写してください。';
        if(n>=50&&!$('#many')) line+='宅配買取は準備中です。まだ発送しないでください。';
      }
      if(extra)line+='トレカ以外の品物は分けて撮り、取扱いをご確認ください。';
      view.textContent=line;
    };
    form.addEventListener('submit',ev=>{ev.preventDefault();result()});
    for(const event of ['input','change']) form.addEventListener(event,result);
    window.addEventListener('pageshow',result);
    result();form.hidden=false;
  }
})();
/* Display two shelf photos only when the corresponding pair of PNCA price links is available. */
(()=>{
 'use strict';
 const block=document.querySelector('body.pc-edition .pc-compare');
 if(!block || block.querySelector('.pn-shelfshot'))return;
 const byCode=code=>block.querySelector('.pc-prices a[href$="#card-'+code+'"]');
 const cards=[byCode('L1-4'),byCode('L6-4')];
 if(cards.some(card=>!card)||!cards[0].textContent.includes('花束')||!cards[1].textContent.includes('羽'))return;
 const label=block.querySelector('.pc-over');
 const saved=label&&label.textContent;
 const pictures=[
  ['milk-white-bouquet.svg','PNCAの売り場。中央の白シャツのトレカは、手前に小さな花の束が見えます。'],
  ['milk-white-feather.svg','同じ売り場の中央の1枚。左手前に白い羽があり、上着には花柄があります。']
 ];
 let failed=false;
 const slots=cards.map((link,i)=>{
   const frame=document.createElement('span');
   const img=document.createElement('img');
   frame.className='pn-shelfshot';
   img.alt=pictures[i][1];img.width=720;img.height=1280;img.decoding='async';
   img.fetchPriority='high';
   frame.append(img);
   return {link,frame,img,text:link.querySelector('u'),initial:link.querySelector('u')?.textContent};
 });
 const restore=()=>{
   failed=true;
   for(const slot of slots){
     slot.frame.remove();
     if(slot.text)slot.text.textContent=slot.initial;
   }
   if(label)label.textContent=saved;
 };
 if(label)label.textContent='PNCAの売り場で撮影　/　各写真の中央の1枚';
 slots.forEach(({link,frame,img,text},i)=>{
    if(failed)return;
    link.prepend(frame);
    if(text)text.textContent='価格表で見る →';
    img.addEventListener('error',restore,{once:true});
    img.src=pictures[i][0];
 });
})();
