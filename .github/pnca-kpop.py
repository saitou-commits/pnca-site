# coding: utf-8
"""Generate the PNCA shopping guides. No external input except reviewed repository files."""
import datetime as dt
import hashlib
import html
import json
import os
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

HOST = 'https://pnca.co.jp'
ROOT = Path('.github')
DIR = Path('kpop')
STATE = ROOT / 'pnca-kpop-state.json'
LANG = {'ja':'日本語','en':'English','zh-Hant':'繁體中文','ko':'한국어'}
SHOP = ('shin-okubo','shinsaibashi')
PHOTOS = ('store-shinokubo-2.jpg','store-shinsaibashi-3.jpg')
JP = ('新大久保','心斎橋')
ADDRESS = ('東京都新宿区百人町1-1-2 第二仙崎ビル1階','大阪府大阪市西区北堀江1-17-1 cor106')
ROMAN = ('1F, 1-1-2 Hyakunincho, Shinjuku-ku, Tokyo 169-0073','cor 106, 1-17-1 Kitahorie, Nishi-ku, Osaka 550-0014')
MAPS = ('https://www.google.com/maps/dir/?api=1&amp;destination=Pancha+Pancha+%E6%96%B0%E5%A4%A7%E4%B9%85%E4%BF%9D%E5%BA%97+%E6%9D%B1%E4%BA%AC%E9%83%BD%E6%96%B0%E5%AE%BF%E5%8C%BA%E7%99%BE%E4%BA%BA%E7%94%BA1-1-2&amp;destination_place_id=ChIJlwWzAACNGGARv8eXp3PLg_4', 'https://www.google.com/maps/dir/?api=1&amp;destination=%E5%A4%A7%E9%98%AA%E5%BA%9C%E5%A4%A7%E9%98%AA%E5%B8%82%E8%A5%BF%E5%8C%BA%E5%8C%97%E5%A0%80%E6%B1%9F1%E4%B8%81%E7%9B%AE17-1')
IG = ('https://www.instagram.com/pnca.tokyo/','https://www.instagram.com/pnca.korea/')
e = html.escape
def need(ok, why):
    if not ok: raise ValueError(why)
def path(slug,lang):
    return 'kpop/'+slug+('' if lang=='ja' else '-'+lang.lower())+'.html'
def url(slug,lang):
    return '/kpop/' if slug=='index' and lang=='ja' else '/'+path(slug,lang)
def choose(lang):
    return lambda *v:v[list(LANG).index(lang)]
def caption(t,i):
    return [t('東京・新大久保','Shin-Okubo, Tokyo','東京・新大久保','도쿄 신오쿠보'),t('大阪・心斎橋','Shinsaibashi, Osaka','大阪・心齋橋','오사카 신사이바시')][i]
def navlink(href,name,current=False):
    return f'<span aria-current="page">{name}</span>' if current else f'<a href="{href}">{name}</a>'
def common(slug,lang,variants,title,description,inside,day='',photo=0):
    t=choose(lang)
    link=HOST+url(slug,lang)
    alts=''.join(f'<link rel="alternate" hreflang="{l}" href="{HOST+url(slug,l)}">' for l in variants)
    labels=''.join(navlink(url(slug,l),LANG[l],l==lang) for l in variants)
    bar=navlink(url('index',lang),t('ガイド','Guides','指南','가이드'),slug=='index')
    bar+=''.join(navlink(url(s,lang),caption(t,i),slug==s) for i,s in enumerate(SHOP))
    image=HOST+'/img/'+PHOTOS[photo]
    schema={'@context':'https://schema.org','@type':'Article' if day else 'CollectionPage' if slug=='index' else 'WebPage',
            'name':title,'description':description,'url':link,'inLanguage':lang}
    if day:
        schema.update({'headline':title,'datePublished':day,'image':image,'mainEntityOfPage':link,
                       'author':{'@type':'Organization','name':'PNCA','url':HOST+'/'}})
    privacy=t('プライバシー','Privacy (Japanese)','隱私權政策（日文）','개인정보 처리방침 (일본어)')
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | PNCA</title><meta name="description" content="{e(description)}">
<link rel="canonical" href="{link}">{alts}
<meta property="og:title" content="{e(title)} | PNCA"><meta property="og:image" content="{image}"><meta property="og:url" content="{link}">
<meta property="og:type" content="{'article' if day else 'website'}"><meta property="og:description" content="{e(description)}">
<meta name="robots" content="max-image-preview:large"><link rel="icon" href="/img/favicon.png"><link rel="stylesheet" href="/kpop/guide.css">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False).replace('<',chr(92)+'u003c')}</script>
<script defer src="/pnca-analytics.js?v=20261228a"></script><script defer src="/kpop/guide.js"></script></head>
<body><header><a class="brand" href="/">PNCA<i> ✦</i></a><nav class="lang" aria-label="Language">{labels}</nav></header>
<main><nav class="nav">{bar}</nav>{inside}</main>
<footer><a href="{url('index',lang)}">K-POP {t('ガイド一覧','guides','購物指南','가이드')}</a><a href="/">PNCA (JP)</a><a href="/privacy.html">{privacy}</a><br>© PNCA Inc.　Pancha Pancha</footer>
</body></html>
'''
def directions(t,i):
    return f'<a class="main" data-map="{("okubo","osaka")[i]}" href="{MAPS[i]}" target="_blank" rel="noreferrer">{t("地図で行き方を見る","Get directions","用地圖導航","길찾기")} ↗</a>'
def shops(lang):
    t=choose(lang)
    return '<div class="grid-photos">'+''.join(f'<a href="{url(s,lang)}"><img width="512" height="512" alt="" src="/img/{PHOTOS[i]}"><b>{caption(t,i)} →</b></a>' for i,s in enumerate(SHOP))+'</div>'
def memo(t,groups,members=()):
    if members:
        form=f'<input id="group" type="hidden" value="{e(groups[0])}"><label for="member">{t("メンバー","Member","成員","멤버")}</label><select id="member">'
        form+=''.join(f'<option value="{e(m)}">{e(n)}　{e(m)}</option>' for m,n,*_ in members)+'</select>'
    else:
        form=f'<label for="group">{t("グループ","Group","團體","그룹")}</label><select id="group">'+''.join(f'<option>{e(g)}</option>' for g in groups)+'</select>'
    cap=t('指定なし','Any price','不限','선택 안 함')
    opts=''.join(f'<option value="{x:,}">¥{x:,}</option>' for x in (1000,1500,2000,3000,5000))
    return f'''<section class="pale"><span class="over">IN STORE</span><h2>{t("店員に見せるメモ","Show this to our staff","把這段日文拿給店員看","직원에게 보여 주세요")}</h2>
<p>{t("探しているカードと予算を選ぶと、店頭で使えるメモができます。","Choose what you are looking for and set a budget. Show the Japanese text below at the shop.","選擇想找的小卡和預算，到店後出示下方日文即可。","찾는 포카와 예산을 선택한 뒤 아래 일본어 문장을 직원에게 보여 주세요.")}</p>
{form}<label for="budget">{t("1枚の予算","Budget per card","每張預算","한 장당 예산")}</label><select id="budget"><option value="">{cap}</option>{opts}</select>
<output class="show" lang="ja" id="memo" aria-live="polite">{e(groups[0])}のトレカはありますか？</output>
<p class="small">{t("表示専用です。送信や取り置きは行いません。","This stays on your screen. It does not send a message or reserve a card.","只顯示在螢幕上，不會傳送或預留商品。","화면에만 표시됩니다. 메시지가 전송되거나 상품이 예약되지 않습니다.")}</p></section>'''
def price_note(t,period):
    period=e(period)
    return t(f'{period} の中古トレカの販売例です。価格は1枚あたり税込。絵柄や状態で変わります。現在の在庫や価格は店頭でご確認ください。',f'Past sales of pre-owned cards ({period}). Prices are per card in yen, including tax. Design and condition matter. Check current stock and prices in store.',f'以下是 {period} 的二手小卡售價範例，每張價格為含稅日圓。依卡面及品相而異，庫存與價格以現場為準。',f'{period} 중고 포토카드 판매 사례입니다. 한 장 기준 세금 포함 가격이며 사진과 상태에 따라 달라집니다. 현재 재고와 가격은 매장에서 확인해 주세요.')
def store(lang,i,day):
    t=choose(lang)
    name=caption(t,i)
    title=t(name+'でK-POPの中古トレカを探す','K-pop photocard shop in '+name,name+'哪裡買 K-pop 二手小卡？',name+' K팝 중고 포카 매장')
    intro=[t('JR新大久保駅から徒歩7分。西武新宿駅からは徒歩2分です。推しのトレカを店頭で1枚ずつ選べます。','Browse individual pre-owned photocards. Walk 7 minutes from JR Shin-Okubo Station or 2 minutes from Seibu-Shinjuku Station.','從 JR 新大久保站步行約 7 分鐘，從西武新宿站只要 2 分鐘。店裡的二手小卡可以一張一張挑。','JR 신오쿠보역에서 걸어서 7분, 세이부신주쿠역에서 2분 거리예요. 원하는 포카를 한 장씩 고를 수 있어요.'),
           t('心斎橋店の最寄りは西大橋駅。北堀江の店舗まで徒歩2分、四ツ橋駅からは5分、心斎橋駅からは10分です。','Find individual photocards in Kitahorie. Nishi-Ohashi Station is closest, just a 2-minute walk. Allow 5 minutes from Yotsubashi or 10 from Shinsaibashi.','店面位於北堀江，離西大橋站最近，走路只要 2 分鐘。從四橋站約 5 分鐘，從心齋橋站約 10 分鐘。','신사이바시점은 기타호리에에 있어요. 니시오하시역에서 도보 2분, 요쓰바시역에서 5분, 신사이바시역에서 10분 거리예요.')][i]
    alt=[t('トレカホルダーの売り場','Photocard holders in Tokyo','新大久保店的卡套展示區','신오쿠보점 포카 홀더 진열대'),t('心斎橋店のショーウィンドウ','The shop window in Osaka','心齋橋店櫥窗','신사이바시점 쇼윈도')][i]
    closure=t('休業日や時間変更は、ご来店前に店舗SNSをご確認ください。','Check the store calendar before visiting. Hours and closing days may change.','出發前請查看最新營業公告，確認休店日和營業時間。','방문하기 전에 매장 SNS에서 휴무일과 영업시간 변동을 확인해 주세요.')
    if i==0 and day<='2027-01-02':
        closure=t('2026年12月29日〜2027年1月2日は休業です。','Closed Dec 29, 2026 – Jan 2, 2027, inclusive.','2026 年 12 月 29 日至 2027 年 1 月 2 日休店。','2026년 12월 29일부터 2027년 1월 2일까지 휴무입니다.')
    data=[[('ILLIT','イロハ','IROHA',880),('Stray Kids','リノ','Lee Know',770),('IVE','レイ','REI',770),('ATEEZ','ミンギ','MINGI',660),('TXT','ボムギュ','BEOMGYU',770)],[('LE SSERAFIM','サクラ','SAKURA',770),('ENHYPEN','ニキ','NI-KI',660),('IVE','イソ','LEESEO',770),('NCT WISH','リク','RIKU',770),('Stray Kids','フィリックス','Felix',770)]][i]
    tr=''.join(f'<tr><td><b>{g}</b><br><small>{t(m,n,n,n)}</small></td><td>¥{p:,}</td></tr>' for g,m,n,p in data)
    body=f'''<div class="hero"><div class="pad"><span class="over">Pancha Pancha · {("Tokyo","Osaka")[i]}</span><h1>{title}</h1><p>{intro}</p>
<p class="guard">11:00 – 18:30 JST　/　{t("通常営業","Regular hours","平常營業時間","일반 영업시간")}</p><p class="minor">{closure}</p>
<div class="tabs">{directions(t,i)}<a href="#stock">{t("価格の例","See prices","售價範例","가격 예시")} ↓</a></div></div><figure><img src="/img/{PHOTOS[i]}" alt="{alt}"><figcaption>{alt}</figcaption></figure></div>
<div class="two"><section><span class="over">01　/　ADDRESS</span><h2>PNCA {JP[i]}店</h2><p lang="ja">{ADDRESS[i]}</p><p class="subtle" lang="en">{ROMAN[i]}</p>{directions(t,i)}</section>
<section><span class="over">02　/　VISIT</span><h2>{t('通常の営業時間','Regular hours','一般營業時間','영업시간')}</h2><div class="hours">11:00 – 18:30 <small>JST</small></div><p class="closed">{closure}</p><a href="{IG[i]}" target="_blank" rel="noreferrer">{t("Instagramで営業日を確認","Check opening days on Instagram","到 Instagram 確認營業日","인스타그램 영업일 확인")} ↗</a></section></div>
<div class="two" id="stock"><section><span class="over">03　/　PHOTOCARDS</span><h2>{t('店頭での販売例','Past photocard prices','過往小卡售價範例','포토카드 판매 사례')}</h2><p class="subtle">{price_note(t,'2026.12.21 – 2026.12.27')}</p><table><tbody>{tr}</tbody></table></section>{memo(t,[g for g,*_ in data])}</div><p><a class="second" href="{url("index",lang)}">{t("K-POPのトレカを探す","Browse K-pop guides","查看更多小卡指南","포카 가이드 보기")} →</a></p>'''
    return common(SHOP[i],lang,LANG,title,intro,body,photo=i)
def citybox(lang):
    t=choose(lang)
    return '<section><span class="over">SHOP INFO</span><h2>'+t('来店前に営業日と地図を確認','Check opening days and directions','確認營業日和路線','영업일과 오시는 길')+'</h2><p>'+t('写真は店舗の様子です。現在の品揃えは店舗により異なります。','Photos show the stores. Selection changes by location and date.','照片為店景，實際商品依分店和日期而異。','매장 사진입니다. 매장과 날짜에 따라 취급 상품은 달라집니다.')+'</p>'+shops(lang)+'</section>'
def article(item,lang):
    t=choose(lang)
    slug,day=item['slug'],item['date']
    title,intro,*paras=item['copy'][lang]
    group=item.get('group','')
    top=f'<div class="hero pure guide-article"><div class="pad"><span class="over">PNCA　/　K-POP　 ·　<time datetime="{day}">{day}</time></span><h1>{e(title)}</h1><p>{e(intro)}</p>'
    if group:
        top+=f'<div class="tabs"><a href="#compare" class="main">{t("価格を見比べる","Compare prices","比對價格","가격 비교")} ↓</a><a href="#ask">{t("店頭メモ","Ask in Japanese","日文詢問卡","일본어 메모")} ↓</a></div>'
    body=top+'</div></div>'
    if group:
        members=item['members']
        both=any(row[3] for row in members)
        prices=[]
        table='<section id="compare"><span class="over">01　/　'+e(group)+'</span><h2>'+t('メンバー別の販売例','Past prices by member','依成員查詢過往售價','멤버별 판매 사례')+'</h2><p>'+price_note(t,item['period'])+'</p>'
        table+='<table class="rates"><thead><tr><th>'+t('メンバー','Member','成員','멤버')+'</th><th>'+caption(t,0)+'</th>'+('<th>'+caption(t,1)+'</th>' if both else '')+'</tr></thead><tbody>'
        for m,n,tk,osaka in members:
            table+=f'<tr><td><b>{e(m if lang=="ja" else n)}</b><br><small>{e(n if lang=="ja" else m)}</small></td>'
            for i,values in enumerate([tk,osaka] if both else [tk]):
                table+='<td>'+(' '.join(f'<span class="yen">¥{v:,}</span>' for v in values) or '—')+'</td>'
                if i==0:
                    prices.extend((m if lang=='ja' else n,v) for v in values)
            table+='</tr>'
        table+='</tbody></table>'
        if both:
            table+='<p class="small">'+t('「—」は掲載例なし。店舗での取扱いや在庫の有無はこの表からはわかりません。','A dash means no example is listed. It does not indicate availability.','「—」表示未列舉售價，並不代表有貨或缺貨。','‘—’는 표시할 예시가 없다는 뜻이며 재고 여부와는 무관합니다.')+'</p>'
        table+='<p class="feature">'+e(paras[0])+'</p></section>'
        def select(k,ix):
            opts=''.join(f'<option value="{v}"'+(' selected' if j==ix else '')+f'>{e(m)}　¥{v:,}</option>' for j,(m,v) in enumerate(prices))
            return f'<label for="c{k}">'+t(f'{k}枚目',f'Card {k}',f'第 {k} 張',f'포카 {k}')+f'</label><select data-price id="c{k}">{opts}</select>'
        idx=next(j for j,v in enumerate(prices) if v[0]!=prices[0][0])
        total=prices[0][1]+prices[idx][1]
        calc=f'''<section><span class="over">02　/　BUDGET</span><h2>{t("新大久保で2枚選ぶなら","Pick two cards in Tokyo","在新大久保挑兩張","신오쿠보에서 두 장 고르기")}</h2>
<p>{t("販売例を2つ選ぶと合計を試せます。同時に購入できるとは限りません。","Try two past prices to plan your budget. The two cards may not be available together.","選兩筆過往售價試算總額，不代表兩張卡同時有貨。","과거 판매 사례 두 가지를 골라 예산을 계산해 보세요. 두 장이 동시에 판매 중이라는 뜻은 아닙니다.")}</p>
{select(1,0)}{select(2,idx)}<div class="total"><b>{t("合計","Total","合計","합계")}</b><output id="sum" aria-live="polite">¥{total:,}</output></div></section>'''
        body+=table+'<div id="ask" class="two">'+calc+memo(t,[group],members)+'</div>'
    else:
        for j,(head,para) in enumerate(zip(paras[::2],paras[1::2]),1):
            body+=f'<section><span class="over">0{j}　/　SHOPPING GUIDE</span><h2>{e(head)}</h2><p class="feature">{e(para)}</p></section>'
        body+='<section class="pale"><h2>'+t('こんなときのひと言','Show this sentence in the shop','到店可以這樣問','직원에게 이렇게 물어보세요')+'</h2><p class="phrase" lang="ja">'+e(item['phrase'])+'</p>'
        if lang!='ja': body+='<p>'+e(item['meaning'][lang])+'</p>'
        body+='</section>'
    return common(slug,lang,item['copy'],title,intro,body+citybox(lang),day)
def hub(lang,items):
    t=choose(lang)
    title=t('東京・大阪でK-POPのトレカを探す','K-pop photocard shopping in Tokyo and Osaka','東京、大阪 K-pop 小卡購物指南','도쿄·오사카 K팝 포카 쇼핑 가이드')
    intro=t('新大久保と心斎橋の行き方、グループごとの販売価格例、トレカの選び方をまとめました。','Find our shops in Shin-Okubo and Shinsaibashi, compare past prices and use Japanese shopping phrases in store.','查詢新大久保和心齋橋的店址、各團過往小卡售價，還有到店出示的日文詢問卡。','신오쿠보와 신사이바시 매장 위치, 그룹별 포카 판매 사례와 매장에서 쓸 수 있는 일본어 메모를 확인하세요.')
    body=f'<div class="hero pure"><div class="pad"><span class="over">PANCHA PANCHA　/　K-POP</span><h1>{title}</h1><p>{intro}</p></div></div><br>'+shops(lang)
    use=[it for it in items if lang in it['copy']]
    groups=sorted((it for it in use if it.get('group')),key=lambda it:it['group'].casefold())
    if groups:
        body+='<section><span class="over">PHOTOCARDS</span><h2>'+t('グループから選ぶ','Find a group','依團體查詢','그룹별로 찾기')+'</h2><div class="jump">'
        body+=''.join(f'<a href="{url(g["slug"],lang)}">{e(g["group"])}</a>' for g in groups)+'</div></section>'
    if use:
        body+='<section><span class="over">GUIDES</span><h2>'+t('新着記事','Latest guides','最新文章','새 글')+'</h2><br>'
        for it in reversed(use):
            a,b,*_=it['copy'][lang]
            body+=f'<a class="guide-row" href="{url(it["slug"],lang)}"><time datetime="{it["date"]}">{it["date"]}</time><b>{e(a)} →</b><small>{e(b)}</small></a>'
        body+='</section>'
    return common('index',lang,LANG,title,intro,body)
def norm(s):
    return re.sub(r'[\W_]+','',unicodedata.normalize('NFKC',s).casefold())
def validate(plan):
    urls,unique,used=set(),set(),set()
    monthly=Counter()
    daily=Counter()
    for it in plan:
        d,slug,c=it['date'],it['slug'],it['copy']
        need(dt.date.fromisoformat(d).isoformat()==d,'date')
        need(re.fullmatch('[a-z][a-z0-9-]{2,70}',slug) and slug not in (*SHOP,'index') and slug not in used,slug)
        used.add(slug)
        need('ja' in c and set(c)<=set(LANG),'languages')
        monthly[d[:7]]+=len(c)
        daily[d]+=len(c)
        group=it.get('group')
        if group:
            need(set(it)=={'date','slug','copy','group','period','members'},slug)
            need(2<=len(it['members'])<=40 and re.fullmatch(r'[0-9. –-]{7,30}',it['period']),slug)
            need(len({a[0] for a in it['members']})==len(it['members']) and len({a[1] for a in it['members']})==len(it['members']),slug)
            for m,n,a,b in it['members']:
                need(m and n and len(m)<=40 and len(n)<=40 and (a or b),slug)
                for pr in (a,b):
                    need(pr==sorted(set(pr)) and len(pr)<=6 and all(type(v)==int and 1<=v<=99999 for v in pr),slug)
            need(sum(bool(a[2]) for a in it['members'])>=2,slug)
            key='group'+norm(group)
            need(key not in unique,group)
            unique.add(key)
        else:
            need(set(it)=={'date','slug','copy','phrase','meaning'} and len(it['phrase'])>=8 and set(it['meaning'])==set(c)-{'ja'},slug)
            key='phrase'+norm(it['phrase'])
            need(key not in unique,slug)
            unique.add(key)
        raw=json.dumps(it,ensure_ascii=False)
        need(not re.search(r'[<>@]|https?:|[0-9]{10}|SAMPLE|未確認|テスト用|必ず買え|在庫あり|免税対応|即日発送|経営者|仕入原価|売上高|[0-9]{2,3}-[0-9]{3,4}-[0-9]{4}',raw,re.I),slug)
        for l,v in c.items():
            need(len(v)==3 if group else len(v) in (6,8,10),slug)
            need(all(isinstance(x,str) and x.strip() for x in v) and len(v[0])>=8 and len(v[1])>=25 and sum(map(len,v))>=(70 if group else 115),slug+' '+l)
            for prefix,string in (('title',v[0]),('lead',v[1])):
                key=prefix+norm(string)
                need(key not in unique,slug+' duplicate '+prefix)
                unique.add(key)
            p=path(slug,l)
            need(p not in urls and p not in {path(base,z) for base in (*SHOP,'index') for z in LANG},slug)
            urls.add(p)
            s=article(it,l)
            need(s.count('<h1>')==1 and f'<link rel="canonical" href="{HOST}/{p}">' in s and s.count('hreflang=')==len(c),p)
    for m,n in sorted(monthly.items()):
        other=31 if m=='2027-01' else 0
        need(n+other<=100,'monthly limit '+m)
        print(m,'K-pop',n,'M!LK reserved',other,'total',n+other)
    need(max(daily.values())<=8,'daily volume')
    return urls
def load():
    records=[]
    for f in sorted(ROOT.glob('pnca-plan-*.json')):
        need(re.fullmatch('pnca-plan-[0-9]{6}(-[a-z0-9]+)?[.]json',f.name),f.name)
        rows=json.loads(f.read_text())
        need(all(it['date'][:7].replace('-','')==f.name[10:16] for it in rows),f.name)
        records+=rows
    return sorted(records,key=lambda a:(a['date'],a['slug']))
def digest(data):
    return hashlib.sha256(data.encode()).hexdigest()
def prepare(day,save):
    need(Path('CNAME').read_text().strip()=='pnca.co.jp' and Path('.nojekyll').is_file(),'site root')
    need(not DIR.is_symlink() and not STATE.is_symlink(),'unexpected path')
    plan=load()
    allpaths=validate(plan)
    need(plan and day>=plan[0]['date'],'not started')
    if day>plan[-1]['date']:raise ValueError('No more scheduled topics. Add the next editorial plan.')
    if (dt.date.fromisoformat(plan[-1]['date'])-dt.date.fromisoformat(day)).days<10:
        print('::warning::Fewer than 10 days of topics remain.')
    now=[it for it in plan if it['date']<=day]
    due={path(it['slug'],l):it for it in now for l in it['copy']}
    previous=json.loads(STATE.read_text()) if STATE.exists() else {}
    known=previous.get('pages',{})
    need(previous.get('day','')<=day,'clock moved backwards')
    need(set(known)<=set(due),'published item removed or moved')
    xml=Path('sitemap.xml').read_text()
    def locs(xml):
        loc=[el.text for el in ET.fromstring(xml).findall('{*}url/{*}loc')]
        need(len(loc)==len(set(loc)) and xml.count('</urlset>')==1,'sitemap')
        return set(loc)
    oldlinks=locs(xml)
    future=allpaths-set(due)
    for p in future:
        need(not Path(p).exists() and HOST+'/'+p not in oldlinks,'future file conflict '+p)
    new=set(due)-set(known)
    missing={due[p]['date'] for p in new}
    need(len(missing)<=2 and len(new)<=10 and (not missing or (dt.date.fromisoformat(day)-dt.date.fromisoformat(min(missing))).days<=1),'missed releases need review')
    out={}
    check=set()
    def stage(p,s):
        fp=Path(p)
        need(not fp.is_symlink() and not fp.parent.is_symlink(),p)
        if not fp.exists() or fp.read_text()!=s:out[p]=s
    for it in now:
        for l in it['copy']:
            p=path(it['slug'],l)
            text=article(it,l)
            if p in known:
                need(Path(p).is_file() and HOST+'/'+p in oldlinks,p+' missing')
                need(digest(text)==known[p] and digest(Path(p).read_text())==known[p],p+' published content changed')
            else:
                need(not Path(p).exists() and HOST+'/'+p not in oldlinks,p+' exists')
                stage(p,text)
            if it['date']==day or p in new:check.add(p)
    generated={'kpop/guide.css':(ROOT/'pnca-kpop.css').read_text(),'kpop/guide.js':(ROOT/'pnca-kpop.js').read_text()}
    for l in LANG:
        generated[path('index',l)]=hub(l,now)
        for i,s in enumerate(SHOP):
            generated[path(s,l)]=store(l,i,day)
    for p,text in generated.items():
        fp=Path(p)
        if p in previous.get('shared',{}):
            need(fp.is_file() and digest(fp.read_text())==previous['shared'][p],'manually edited '+p)
            if p.endswith('.html'):need(HOST+('/kpop/' if p=='kpop/index.html' else '/'+p) in oldlinks,p)
        else: need(not fp.exists(),p+' conflict')
        stage(p,text)
    check.update(('kpop/index.html','kpop/guide.css','kpop/guide.js'))
    hp=Path('index.html').read_text()
    marker='<aside id="pn-line" aria-label="店舗へのお問い合わせ">'
    banner='<nav aria-label="K-POP" id="pnca-kpop-link" style="display:flex;align-items:center;gap:12px 20px;flex-wrap:wrap;margin:0 0 24px;padding:15px 18px;border-radius:14px;background:#edf1ff;color:#162680"><a style="font-weight:750" href="/kpop/">K-POPトレカを探す　東京・大阪 →</a><a lang="en" href="/kpop/index-en.html">English</a><a lang="zh-Hant" href="/kpop/index-zh-hant.html">繁體中文</a><a lang="ko" href="/kpop/index-ko.html">한국어</a></nav>'
    if not previous:
        need(hp.count(marker)==1 and 'id="pnca-kpop-link"' not in hp,'home changed')
        stage('index.html',hp.replace(marker,banner+'\n    '+marker))
    else:need(hp.count('id="pnca-kpop-link"')==1 and 'href="/kpop/"' in hp,'home link missing')
    for p in sorted(out):
        if not p.endswith('.html'):continue
        target=HOST+({'index.html':'/','kpop/index.html':'/kpop/'}.get(p,'/'+p))
        tag='<loc>'+target+'</loc>'
        if target in oldlinks:
            need(xml.count(tag)==1,target)
            xml=re.sub(re.escape(tag)+r'(?:<lastmod>[^<>]*</lastmod>)?',tag+'<lastmod>'+day+'</lastmod>',xml)
        else:
            xml=xml.replace('</urlset>','  <url>'+tag+'<lastmod>'+day+'</lastmod></url>\n</urlset>')
        check.add(p)
    need(oldlinks<=locs(xml),'removed URLs')
    stage('sitemap.xml',xml)
    for p,text in out.items():
        if not p.startswith('kpop/') or not p.endswith('.html'): continue
        for link in re.findall(r'(?:href|src)="([^"]+)"',text):
            x=urlsplit(html.unescape(link))
            need(x.netloc in ('','pnca.co.jp','www.google.com','www.instagram.com'),p+' external path')
            if x.netloc not in ('','pnca.co.jp') or not x.path:continue
            dest=x.path.lstrip('/')+('index.html' if x.path.endswith('/') else '')
            need(dest in out or Path(dest).is_file(),p+' -> '+dest)
    if out:
        state={'day':day,'pages':{**known,**{p:digest(out[p]) for p in new}},'shared':{p:digest(txt) for p,txt in generated.items()}}
        stage(str(STATE),json.dumps(state,sort_keys=True,indent=2)+'\n')
    for p in out:
        need(p in ('sitemap.xml','index.html',str(STATE)) or re.fullmatch('kpop/[a-z0-9-]+[.](html|css|js)',p),p)
    print('Daily edition',day,'new',len(new),'total',len(due),'remaining',len(future),'changed',len(out))
    if save:
        DIR.mkdir(exist_ok=True)
        for p,text in out.items():Path(p).write_text(text)
    return sorted(out),sorted(check|{'sitemap.xml'})
def main():
    need(len(sys.argv)==2 and sys.argv[1] in ('check','publish'),'check or publish')
    today=dt.datetime.now(dt.timezone(dt.timedelta(hours=9))).date().isoformat()
    files,verify=prepare(today,sys.argv[1]=='publish')
    if 'GITHUB_OUTPUT' in os.environ:
        with open(os.environ['GITHUB_OUTPUT'],'a') as f:
            print('files='+' '.join(files),file=f)
            print('verify='+' '.join(verify),file=f)
if __name__=='__main__':main()
