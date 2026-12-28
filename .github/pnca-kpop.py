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

# Curated editorial information, independent of price examples.
OLD_EDITION = {'kpop/illit.html': '0f160e57ab1dcc988df9b847fdd060c75f62f6851468e2a2656429d9233b6898',
 'kpop/illit-en.html': 'f892c490f42c1fb7c1c31722e1f0262216cda832cb42c4e7861631c6f168243c',
 'kpop/illit-zh-hant.html': 'cf2b405d721bed2066d48920ded90415a078854638e63ccd87f841763f35a21e',
 'kpop/illit-ko.html': '7c02282fa2f804ed25b6c7f90b343100eaa2ba3727cefb88898f0b3e521ed27f',
 'kpop/stray-kids.html': '4ca652159098aeb03e4ab4f0d93afbeea46f882dcc46d04f52d567b43f77359c',
 'kpop/stray-kids-en.html': '77ceb673667c8aa4da2278b856c216e45c596d8a3d15326cc46dea063e250571',
 'kpop/stray-kids-zh-hant.html': 'f933cedbf8dcd9551fcba2d95551a660db4d3f734eb297cf5b08ae3c32b020f2',
 'kpop/stray-kids-ko.html': '5bdefd5b70f999c6fc1a4b3dec17bc919848f4417bd18c53e1b4bdcf34631052',
 'kpop/ateez.html': '40719ff562640153e7e8d4c74b0423da34dcad9a88f5fdfe063e645420d47b95',
 'kpop/ateez-en.html': '425525f09fa4936206354b064a90f869df6c36c7003e96d81001caae409bd662'}
NOTES = {'illit': {'release': '時よ止まれ',
           'url': 'https://illit-official.jp/news/f6a1de88accf?CateID=&SearchWord=',
           'guide': {'ja': 'ウォンヒの「時よ止まれ」はどの盤？|ユニット盤に入るソロトレカなら、ウォンヒとイロハはB、モカ・ミンジュ・ユナはAです。「ユニット盤のソロ」と「2人以上が写ったユニットフォト」は別の探し物。1人で写っているかも伝えてください。|透ける素材や正方形のカードなら、初回限定盤のクリアフォトカードやスクエアフォトカードと照合してみてください。写真の背景に加えて、形も手がかりになります。',
                     'en': 'Looking for WONHEE on Toki yo Tomare?|For a solo card from a unit edition, look for ユニット盤B for '
                           'WONHEE or IROHA. Version A covers YUNAH, MINJU and MOKA. A solo inclusion from a unit edition can '
                           'still show just one person.|If your reference is transparent or square, check the clear and square '
                           'cards in the limited edition. The shape can narrow the search even without a photo of the back.',
                     'zh-Hant': '找 WONHEE 的《時よ止まれ》，要看哪一版？|若想找分隊版內附的單人卡，WONHEE 和 IROHA 在 B 版，YUNAH、MINJU 和 MOKA 在 A '
                                '版。分隊版也有單人卡，記得說清楚照片上有幾個人。|如果是透明卡或方形卡，先對照初回限定盤的透明卡和方卡。沒有背面圖片時，形狀也能幫忙縮小範圍。',
                     'ko': '원희의 ‘時よ止まれ’ 포카는 어느 버전일까요?|유닛반에 들어 있던 개인 포카를 찾는다면 원희와 이로하는 B, 윤아·민주·모카는 A를 보세요. 유닛반에 든 개인 포카와 여러 명이 '
                           '함께 찍은 유닛 포카는 달라요.|투명하거나 정사각형이라면 초회 한정반의 클리어 포토카드와 스퀘어 포토카드를 먼저 비교해 보세요.'},
           'phrase': '『時よ止まれ』のユニット盤Bに入っていたウォンヒのソロトレカを探しています。',
           'rows': [['YUNAH · MINJU · MOKA', 'ユニット盤 A'], ['WONHEE · IROHA', 'ユニット盤 B'], ['CLEAR / SQUARE', '初回限定盤']],
           'price': [990, None]},
 'stray-kids': {'release': 'Hollow',
                'url': 'https://www.straykidsjapan.com/hollow/',
                'guide': {'ja': '「Hollow」のタワレコ特典はどの絵柄？|タワレコの購入特典を探しているなら絵柄Bです。Sony Music '
                                'ShopはA、HMVとローソンのLoppiはC。3種類ともメンバー別で、リノを探すなら「Hollow・タワレコ・リノ」の3語で伝わります。|「初回生産限定盤B」のBはCDの形態。「絵柄B」のBは購入特典を指します。友達に頼まれたら、どちらのBかを先に確かめておくと安心です。',
                          'en': 'Which Hollow card came from Tower Records?|The Tower Records bonus was design B. Sony Music '
                                'Shop offered A, and HMV and Lawson’s Loppi offered C. For Lee Know, show the staff '
                                '“Hollow・タワレコ・リノ”. タワレコ is short for Tower Records.|The B in 初回生産限定盤B identifies a CD edition. '
                                'The B in 絵柄B identifies a store bonus. Check which one you need before buying.',
                          'zh-Hant': '《Hollow》的 Tower Records 特典是哪一款？|Tower Records 是圖案 B，Sony Music Shop 是 A，HMV 及 Lawson Loppi '
                                     '是 C。想找 Lee Know，可以把「Hollow・タワレコ・リノ」給店員看。|「初回生産限定盤B」是唱片版本，「絵柄B」是店舖特典圖案。請朋友代購時，記得寫清楚是哪一種 B。',
                          'ko': '‘Hollow’ 타워레코드 특전은 어떤 버전일까요?|타워레코드는 도안 B, Sony Music Shop은 A, HMV와 로손 Loppi는 C예요. 리노를 찾는다면 '
                                '‘Hollow・タワレコ・リノ’라고 보여 주세요.|‘初回生産限定盤B’는 음반 버전이고 ‘絵柄B’는 구매 특전 도안이에요. 같은 B라도 어느 쪽인지 먼저 확인하세요.'},
                'phrase': '『Hollow』のタワレコ購入特典、絵柄Bのリノを探しています。CD封入のカードとは別のものです。',
                'rows': [['Sony Music Shop', 'A'], ['TOWER RECORDS', 'B'], ['HMV / Loppi', 'C']],
                'price': [770, 770]},
 'ateez': {'release': 'Ashes to Light',
           'url': 'https://ateez-official.jp/contents/963969',
           'guide': {'ja': 'サンの「Ashes to '
                           'Light」を盤ごとに見分けるには？|元のCDが手元にあれば、背表紙の品番が近道です。UMCK-1800は通常盤で初回生産分のトレカは全8種。UMCK-7279は初回盤で全16種からの封入でした。|ATINY盤には別のセルカ絵柄があります。下の数字は発売時に用意された絵柄の種類です。同じサンでも、値段の違いだけで盤は分かりません。',
                     'en': 'Which Ashes to Light card are you missing?|Check the CD spine if you still have it. UMCK-1800 is the '
                           'standard edition, with eight designs in the first run. UMCK-7279 is the limited edition with 16 '
                           'designs.|The ATINY edition has its own selfies. Numbers below count original designs. A price '
                           'difference between two SAN cards cannot tell you which album they came from.',
                     'zh-Hant': '',
                     'ko': ''},
           'phrase': '『Ashes to Light』の通常盤に入っていたサンのトレカを探しています。品番はUMCK-1800です。',
           'rows': [['UMCK-7279', '初回盤 · 16'], ['UMCK-1800', '通常盤 · 8'], ['ATINY', 'セルカ · 16']],
           'price': [660, None]},
 'nct-wish': {'release': 'WISHFUL',
              'url': 'https://www.nct-jp.net/news/detail.php?id=1120979',
              'guide': {'ja': '「WISHFUL」のケミトレカ、AとBどっち？|クリスマスプレゼントBOXから出たカードをもう一度探しているなら、ケミトレカAの全6種から絞れます。ユウシと一緒に写っている人の名前も添えてみましょう。|「ケミ」だけでは同じ組み合わせの別カットが残ります。袋や箱の写真があれば、作品名とBOX表記を一緒に見せてください。',
                        'en': '',
                        'zh-Hant': '《WISHFUL》的雙人卡要找 A 還是 B？|如果原本是聖誕禮物 BOX 版，先從六款「ケミトレカA」找起。想找 YUSHI '
                                   '的雙人卡，也請記下同框的另一位成員。|同一組合可能有不同照片。保留盒子或包裝的照片，把作品名和 BOX 版本一起給店員看。',
                        'ko': ''},
              'phrase': '『WISHFUL』のクリスマスプレゼントBOXに入っていたケミトレカAを探しています。',
              'rows': [['Christmas Present BOX', 'ケミ A · 6'], ['ケミ', '2人以上'], ['セルカ', 'SELFIE']],
              'price': [880, 770]},
 'ive': {'release': 'Be Alright',
         'url': 'https://ive-official.jp/mob/news/newsShw.php?aff=ROBO004&cd=OF10285&site=DIVE',
         'guide': {'ja': '「Be Alright」のI盤、同じ名前で大きさが違う？|初回生産限定盤Iには、A4サイズのフォトカードと、全6種から1枚入るフォトカードの両方があります。どちらもI ver.です。|「レイのI '
                         'ver.」を頼まれたら、ファイルに入れる1枚か、A4の大判かを確認しましょう。スマホの写真だけでは縮尺が分からないことがあります。',
                   'en': 'Two sizes with the same I ver. label?|Be Alright limited edition I includes an A4 photo and a separate '
                         'card drawn from six designs. Both carry the I ver. label.|If a friend asks you for REI, check whether '
                         'they need the A4 print or the smaller card for a binder. A cropped reference photo can hide the size.',
                   'zh-Hant': '',
                   'ko': ''},
         'phrase': '『Be Alright』のI盤で、通常サイズのレイのカードを探しています。大判のほうは持っています。',
         'rows': [['I ver. · A4', '210 × 297 mm'], ['I ver. · PHOTO CARD', '6 designs']],
         'price': [880, 770]},
 'txt': {'release': 'STILL DREAMING',
         'url': 'https://txt-official.jp/schedule/sawHmhMGNl5w%3D',
         'guide': {'ja': '「STILL DREAMING」の通常盤とショップ限定盤を照合|通常盤の初回プレスはStandard Ver.。Weverse Shop JAPAN限定盤とUNIVERSAL MUSIC '
                         'STORE限定盤は、それぞれ別のバージョンです。|購入履歴に品番しか残っていなければ、下の対応表が使えます。「ショップで買った通常盤」と「ショップ限定盤」の区別にも役立ちます。',
                   'en': 'Which STILL DREAMING edition did you buy?|The first standard pressing included the Standard Ver. card. '
                         'Weverse Shop JAPAN and Universal Music Store each had a separate edition.|Match the catalogue number '
                         'on your receipt to the list below. Buying the standard album at a particular shop does not turn it '
                         'into the shop edition.',
                   'zh-Hant': '',
                   'ko': '‘STILL DREAMING’의 어느 버전을 샀나요?|통상반 초회 프레스에는 Standard Ver.가 들어갔어요. Weverse Shop JAPAN과 UNIVERSAL MUSIC '
                         'STORE는 각각 별도 한정반이 있었어요.|주문 내역에 남은 품번을 아래 표와 비교하면 매장에서 산 통상반인지 그 매장의 한정반인지 구분할 수 있어요.'},
         'phrase': '『STILL DREAMING』のWeverse Shop JAPAN盤に入っていたボムギュのフォトカードを探しています。',
         'rows': [['TYCT-69191', 'Standard'], ['PROV-1009', 'Weverse Shop JAPAN'], ['PDCV-1113', 'UNIVERSAL MUSIC STORE']],
         'price': [770, None]},
 'le-sserafim': {'release': 'DIFFERENT',
                 'url': 'https://www.le-sserafim.jp/discography/fzkrlb',
                 'guide': {'ja': '「PHOTOCARD盤」はどれ？|「DIFFERENT」にはPHOTOCARDという名前の形態があります。品番はPROV-5047。サクラのソロジャケット盤はTYCT-39287、カズハはTYCT-39289です。|カード単品が欲しいときは、元の盤名に「中に入っていたカードだけ」と添えると、CD本体を探している場合と区別できます。',
                           'en': 'What does PHOTOCARD mean on the listing?|DIFFERENT has an album edition actually called '
                                 'PHOTOCARD, catalogue number PROV-5047. The solo covers for SAKURA and KAZUHA have different '
                                 'codes.|Say カードだけ if you want the loose card. Otherwise the seller may think you want the '
                                 'entire CD package.',
                           'zh-Hant': '「PHOTOCARD盤」是什麼？|《DIFFERENT》確實有一款名叫 PHOTOCARD 的專輯，編號是 PROV-5047。SAKURA 和 KAZUHA '
                                      '的個人封面版各有不同編號。|只想找拆售小卡時，可以補充「カードだけ」，讓店員知道你不需要整盒 CD。',
                           'ko': ''},
                 'phrase': '『DIFFERENT』のサクラのソロジャケット盤を探しています。品番はTYCT-39287です。',
                 'rows': [['PHOTOCARD', 'PROV-5047'], ['SAKURA', 'TYCT-39287'], ['KAZUHA', 'TYCT-39289']],
                 'price': [770, 770]},
 'enhypen': {'release': '宵 -YOI-',
             'url': 'https://enhypen-jp.weverse.io/news/nrbemkd8xBjk%3D',
             'guide': {'ja': '「宵」のスペシャルボックス、特典Aを探すには？|Weverse '
                             'Shopのスペシャルボックス盤購入特典Aは、メンバー別の全7種から1枚です。ニキなら「宵・Weverse特典A・NI-KI」までメモすると絞れます。|開封時の写真にCD本体と別の袋が写っていれば、どこで買ったかも確認しましょう。購入先が分かると特典を調べやすくなります。',
                       'en': 'Where did the YOI bonus marked A come from?|For the special box, Weverse Shop offered a bonus A '
                             'drawn from seven member designs. To ask for NI-KI, show “宵・Weverse特典A・NI-KI”.|If you still have an '
                             'unboxing photo, look for a separate sleeve and check the store on your receipt. That helps '
                             'distinguish a retail bonus from an inclusion.',
                       'zh-Hant': '',
                       'ko': ''},
             'phrase': '『宵』のスペシャルボックス盤をWeverse Shopで買った時の特典Aで、ニキを探しています。',
             'rows': [['Weverse Shop', '特典 A'], ['A', '7 designs']],
             'price': [660, 660]},
 'aespa': {'release': 'Hot Mess',
           'url': 'https://aespa-official.jp/news/hotmess-detail/',
           'guide': {'ja': '「Hot Mess」は作品名？ それとも盤の名前？|作品名と同じHot Mess Ver.のほかに、Limited EditionとPoster '
                           'Ver.があります。それぞれトレカの絵柄は4種です。|カリナのポスター盤の絵柄なら「Hot Mess・Poster Ver.・カリナ」と伝えます。作品名だけで探していたときより候補を絞れます。',
                     'en': 'Is Hot Mess the title or the version?|Both. The Japanese single came in Hot Mess, Poster and Limited '
                           'Edition versions, each with four trading card designs.|If you want KARINA from the poster edition, '
                           'show “Hot Mess・Poster Ver.・カリナ”. The title alone leaves several possibilities.',
                     'zh-Hant': 'Hot Mess 是作品名還是版本名？|兩者都是。除了 Hot Mess Ver.，還有 Limited Edition 和 Poster Ver.，三種版本各有四款小卡。|如果要找海報版的 '
                                'KARINA，請把「Hot Mess・Poster Ver.・カリナ」一起給店員看。',
                     'ko': ''},
           'phrase': '『Hot Mess』のPoster Ver.に入っていたカリナのトレカを探しています。',
           'rows': [['Limited Edition', '4 designs'], ['Hot Mess Ver.', '4 designs'], ['Poster Ver.', '4 designs']],
           'price': [880, None]},
 'ald1': {'release': 'EUPHORIA',
          'url': 'https://special.alphadriveone.jp/euphoria/',
          'guide': {'ja': '「EUPHORIA」の会場特典は、どの会場かも手がかり|発売イベントのCD購入特典には、会場ごとに写真が異なるセルカトレカがありました。同じメンバーでも、行った会場が違えば探す絵柄が変わります。|ユニットのポストカードもあるので、友達に頼むときは「会場名・セルカ・メンバー名」をひとまとめに。会場名が不明なら参加日を控えます。',
                    'en': 'Which EUPHORIA event bonus?|The CD purchase event used different selfie designs at different venues. '
                          'Ask your friend which venue they attended before matching a member.|The unit postcards are another '
                          'item. Save the venue, member and the word セルカ for a selfie. If the venue is unclear, keep the event '
                          'date.',
                    'zh-Hant': '',
                    'ko': ''},
          'phrase': '『EUPHORIA』のイベント会場で配られたサンウォンのセルカトレカを探しています。',
          'rows': [['会場限定', 'VENUE'], ['ユニット', 'POSTCARD']],
          'price': [770, 770]},
 'twice': {'release': 'ENEMY',
           'url': 'https://www.twicejapan.com/feature/ENEMY',
           'guide': {'ja': '「ENEMY」のサナを探すなら、ソロ盤かA・B盤か|初回限定盤AとBは、共通の全20種から1枚。ソロジャケット盤はそのメンバーのセルフィーが5種あり、2枚封入の仕様です。|同じサナのソロ盤を買った人同士でも、持っている絵柄が違う場合があります。既に持っている2枚を並べた写真があると、重複を避けやすくなります。',
                     'en': 'Does the SANA cover identify the exact cards?|ENEMY editions A and B share a pool of 20 designs. A '
                           'solo jacket comes with two selfies from five designs for that member.|Two fans with the SANA cover '
                           'can have different pairs. Photograph the two you own side by side to rule out doubles while '
                           'shopping.',
                     'zh-Hant': '',
                     'ko': ''},
           'phrase': '『ENEMY』のサナのソロジャケット盤に入っていたセルフィートレカを探しています。',
           'rows': [['A / B', '20 designs'], ['SOLO', '5 designs / member']],
           'price': [770, None]},
 'seventeen': {'release': '消費期限',
               'url': 'https://www.seventeen-17.jp/posts/discography/bybyte',
               'guide': {'ja': '「消費期限」のAをもう1枚、どちらのA？|初回限定盤Aには「セルフィーフォトカードA」と「フォトカードA」があります。それぞれ全13種です。「ジョンハンのA」まで同じでも候補はひとつに決まりません。|両方そろえたいなら、持っているほうの写真と「もう片方を探しています」というメモを一緒に見せてください。',
                         'en': 'Two A cards for the same member?|The Japanese single Shohikigen, limited edition A, has two '
                               'series with A in their names. One is a selfie series and one is the regular photo series, each '
                               'with 13 designs.|If you want the matching card, show a photo of the one you own and point to the '
                               'other series below.',
                         'zh-Hant': '',
                         'ko': '‘消費期限’에 A가 두 가지인가요?|초회 한정반 A에는 셀피 포토카드 A와 일반 포토카드 A가 있어요. 각각 13종이라 ‘정한 A’만으로는 한 장을 고르기 어려워요.|한 '
                               '쌍을 모으고 있다면 갖고 있는 쪽의 사진을 보여 주고 아래 표에서 다른 종류를 가리켜 보세요.'},
               'phrase': '『消費期限』初回限定盤Aのジョンハンで、セルフィーのほうを探しています。',
               'rows': [['セルフィーフォトカード A', '13 designs'], ['フォトカード A', '13 designs']],
               'price': [770, None]},
 'treasure': {'release': 'REBOOT CAFE',
              'url': 'https://ygex.jp/treasure/goods/items.php?id=1002200',
              'guide': {'ja': '「BONA BONA」のMV衣装が目印のカフェグッズ|REBOOT '
                              'CAFEの販売グッズには、MV衣装で撮られた全10種のトレカがありました。衣装に見覚えがあるなら、先にカフェのグッズ一覧で画像を見比べてみてください。|「REBOOT」だけではアルバムを指す場合もあります。商品写真と一致したら「CAFE・MV衣装・メンバー名」までメモしておきましょう。',
                        'en': 'Do you remember the BONA BONA outfits?|The REBOOT CAFE goods included a set of ten possible '
                              'trading card designs with outfits from the music video. Compare the photo with the official café '
                              'goods listing first.|REBOOT by itself can also mean the album. Add CAFE, the music video outfit '
                              'and the member name when asking.',
                        'zh-Hant': '',
                        'ko': ''},
              'phrase': '『REBOOT CAFE』のグッズで、MV衣装のアサヒのトレカを探しています。',
              'rows': [['BONA BONA', 'MV'], ['CAFE', '10 designs']],
              'price': [660, 770]},
 'boynextdoor': {'release': 'One and Only · Japanese Ver.',
                 'url': 'https://boynextdoor-official.jp/news/a8781849634d',
                 'guide': {'ja': 'ユニットフォトカードの「C」はどの盤？|「One and '
                                 'Only」の日本語版が入ったCDでは、通常盤に全9種のユニットフォトカードCがありました。初回限定盤AとBのソロカードはそれぞれ別のバージョンです。|元の購入明細があれば下の品番を確認。ユニット写真は写っている人の名前を全員分メモすると選びやすくなります。',
                           'en': 'Where does the C unit card come from?|The standard Japanese CD featuring One and Only included '
                                 'one of nine C unit cards. Limited editions A and B had their own solo versions.|Match a '
                                 'receipt to the catalogue numbers below. For a unit photo, list everyone in the shot so you can '
                                 'distinguish different pairings.',
                           'zh-Hant': '',
                           'ko': ''},
                 'phrase': '品番UPCH-6031の通常盤に入っていたユニットフォトカードCを探しています。',
                 'rows': [['UPCH-7671', 'A'], ['UPCH-7672', 'B'], ['UPCH-6031', 'UNIT C']],
                 'price': [660, None]},
 'riize': {'release': 'Lucky',
           'url': 'https://riizeofficial.jp/discography/luckey/',
           'guide': {'ja': '「Lucky」通常盤のユニットカードは何種類？|通常盤の初回プレスには、縦85mm・横55mmのユニットフォトカードが全15種。ウォンビンの名前だけで探すより、隣のメンバーの名前も伝えると候補が絞れます。|ケースも選ぶなら内寸とカードを比較しましょう。スリーブを付けたまま入れたい場合は、その外寸が基準です。',
                     'en': 'Which Lucky unit photo fits your binder?|The first standard pressing came with one of 15 unit '
                           'photos, 55 mm wide by 85 mm tall. For WONBIN, also note the person beside him.|Check the inside of '
                           'the pocket, not the outer case. If you keep cards sleeved, measure the sleeve first.',
                     'zh-Hant': '',
                     'ko': ''},
           'phrase': '『Lucky』通常盤の初回プレスに入っていたユニットフォトカードを探しています。',
           'rows': [['通常盤', 'UNIT · 15'], ['PHOTO CARD', '55 × 85 mm']],
           'price': [660, None]},
 'tws': {'release': 'はじめまして',
         'url': 'https://tws-official.jp/news/fb93883e0dcb?CateID=&SearchWord=',
         'guide': {'ja': '「はじめまして」のソロカード、幅は何ミリ？|初回限定盤Aのソロフォトカードは横54mm・縦85mmで全6種。台紙と一体になったケースに入れるときは、収納部分の幅と、表から見える窓の幅を別々に確認します。|例えば窓の幅が50mmなら、中央に置いた場合は左右が約2mmずつ隠れます。顔や小物が端にある絵柄はここをチェック。',
                   'en': 'How wide is the Hajimemashite solo card?|The edition A solo photos are 54 × 85 mm, with six designs. '
                         'Check the holder pocket and the visible window separately.|For example, a centred 54 mm card loses '
                         'about 2 mm of the picture on each side behind a 50 mm window. Look at the edges of the portrait before '
                         'picking a frame.',
                   'zh-Hant': '',
                   'ko': ''},
         'phrase': 'TWSのジフンで『はじめまして』の初回限定盤Aのソロフォトカードを探しています。',
         'rows': [['初回限定盤 A', 'SOLO · 6'], ['PHOTO CARD', '54 × 85 mm']],
         'price': [770, None]},
 'cortis': {'release': 'COLOR OUTSIDE THE LINES',
            'url': 'https://store-annex.universal-music.co.jp/product/dsku14653/',
            'guide': {'ja': '55×85mmと60×90mm、どちらがトレカ？|「COLOR OUTSIDE THE '
                            'LINES」の公式商品ページでは、55×85mmがトレカ本体、60×90mmがスリーブです。スリーブごと入れる場合、幅58mmのポケットには収まりません。|中古で見つけたときは、本体だけかスリーブも付くかを店頭で確認してください。公式の封入内容と単品販売の内容は異なる場合があります。',
                      'en': 'Why are there two measurements?|The listed edition of COLOR OUTSIDE THE LINES has a 55 × 85 mm card '
                            'and a 60 × 90 mm sleeve. A 58 mm pocket would fit the bare card in width, but not that '
                            'sleeve.|Check whether a pre-owned card comes with its original sleeve before you pick a binder.',
                      'zh-Hant': '為什麼有兩組尺寸？|《COLOR OUTSIDE THE LINES》商品頁上的 55 × 85 mm 是小卡，60 × 90 mm 是卡套。寬 58 mm '
                                 '的內頁袋可以放裸卡，放不下原本的卡套。|二手單卡不一定附原卡套，買卡冊前可以先確認實際內容。',
                      'ko': ''},
            'phrase': '『COLOR OUTSIDE THE LINES』のトレカとスリーブをセットで探しています。',
            'rows': [['PHOTO CARD', '55 × 85 mm'], ['SLEEVE', '60 × 90 mm']],
            'price': [1320, None]},
 'nct-dream': {'release': 'Moonlight',
               'url': 'https://nct-jp.net/discography/detail.php?id=1020320',
               'guide': {'ja': '「Moonlight」のポスター盤、表紙と同じ人が出る？|ポスター盤で封入されるトレカBは全7種からランダムです。ジェノのポスターを持っていても、中のカードがジェノとは限りません。|8cmCD盤のトレカはAです。ポスターのメンバーと、今探しているトレカのメンバーを別々にメモしましょう。',
                         'en': 'Does the Moonlight poster predict the card?|Poster editions include a random B card from seven '
                               'designs. A JENO poster does not guarantee a JENO card.|The 8 cm CD uses the A series. Keep the '
                               'poster member and the card member as two separate details on your shopping list.',
                         'zh-Hant': '',
                         'ko': ''},
               'phrase': 'NCT DREAMの『Moonlight』で、ポスター盤のトレーディングカードBを探しています。',
               'rows': [['8 cm CD', 'A · 7'], ['POSTER', 'B · 7']],
               'price': [660, None]},
 'bts': {'release': 'BTS, THE BEST',
         'url': 'https://bts-official.jp/news/nUwfrZhv1_Go%3D',
         'guide': {'ja': '「BTS, THE '
                         'BEST」通常盤のクリアカードは2枚で一組？|初回プレスの通常盤には、同じメンバーのクリアカードが2枚。アルバムの衣装Aと「血、汗、涙」の絵柄が組になっています。|テテの1枚を持っているなら、下のどちらが足りないかをチェック。中古での単品販売では、2枚一緒とは限りません。',
                   'en': 'Which clear card completes the pair?|In the first standard pressing of BTS, THE BEST, two clear cards '
                         'featured the same member. One used outfit A and the other a Blood Sweat & Tears image.|If you already '
                         'own one V card, check which design you still need. A second-hand price tag may cover just one of the '
                         'two.',
                   'zh-Hant': '前後兩張透明卡怎麼配成一組？|《BTS, THE BEST》通常盤首批內附兩張同一成員的透明卡，一張是專輯造型 A，另一張是《血、汗、涙》的照片。|已經有一張 V '
                              '的卡，可以先確認缺哪款。二手店標價可能只包含一張。',
                   'ko': ''},
         'phrase': '『BTS, THE BEST』通常盤のクリアフォトカードで、Vの「血、汗、涙」の絵柄を探しています。',
         'rows': [['01', 'BTS, THE BEST · A'], ['02', '血、汗、涙']],
         'price': [990, None]},
 'nct-127': {'release': 'LOVEHOLIC',
             'url': 'https://nct-jp.net/discography/detail.php?id=1018040',
             'guide': {'ja': '「LOVEHOLIC」Bタイプは同じ人でも2種類|トレカのAタイプは全9種。Bタイプは各メンバーの写真が2種類あるため、ユウタのBを1枚持っていても、もう1種類を探すことができます。|手持ちの写真しかない場合は「この写真と違うほう」と添えてください。画像と同じものを探していると誤解されにくくなります。',
                       'en': 'Why are there two YUTA B cards?|The LOVEHOLIC A series had nine designs. B has two different '
                             'pictures for each member, so there is a second YUTA B pose to look for.|If you show your own photo '
                             'for comparison, say “この写真と違うほう” to make clear you want the other pose.',
                       'zh-Hant': '',
                       'ko': ''},
             'phrase': 'NCT 127の『LOVEHOLIC』、Bタイプのユウタで、手持ちと違うほうを探しています。',
             'rows': [['TYPE A', '9 designs'], ['TYPE B', '2 / member']],
             'price': [None, None]}}
ASSETS = {'kpop/photo-illit-20261209-1.jpg': ('https://pbs.twimg.com/media/HZAGYxSaUAAQkt1.jpg',
                                     '7af333063affe00294b2f1098deac054eea9ac7c1557577a3ec84903ffb92235'),
 'kpop/photo-illit-20261209-2.jpg': ('https://pbs.twimg.com/media/HZAGYxXbsAAzTSh.jpg',
                                     'a7e928c0a443e510f9e431f337699bff54e91879e1df4327bcc5288ed24cddcf'),
 'kpop/photo-illit-20261209-3.jpg': ('https://pbs.twimg.com/media/HZAGYxWa8AAW5aa.jpg',
                                     '4992d9e75cb2e0b27e4f6b0319b3d637e9baa207de5d03f44efc26fc687c8800'),
 'kpop/photo-nct-wish-20261212-1.jpg': ('https://pbs.twimg.com/media/HZUIsZRbYAA_A8i.jpg',
                                        '8d9c9584872b29eed3ee82824cd47c1cdeedf97dd9a49f5746680cd47483c8a3'),
 'kpop/photo-nct-wish-20261212-2.jpg': ('https://pbs.twimg.com/media/HZUIsYyaIAAOY5K.jpg',
                                        '73fd6bd4f2c8eab846c037fd2fae762188d251662f301ff810cb1e4b455f27a7'),
 'kpop/photo-nct-wish-20261212-3.jpg': ('https://pbs.twimg.com/media/HZUIsYuawAAfAme.jpg',
                                        '683e1265cd1270392e7c927359d2f7fc5a0d38155a5619563d1812c42f1fbb7d'),
 'kpop/photo-ald1-20261204-1.jpg': ('https://pbs.twimg.com/media/HYqTFR0awAEfzty.jpg',
                                    '9ccd3c21bfc6aa639f7f4870ffcf21d69d61ec5350094db8257dea3b23ce2825'),
 'kpop/photo-ald1-20261204-2.jpg': ('https://pbs.twimg.com/media/HYqTFRya4AAMb1V.jpg',
                                    'db2c00e8fdd7f92507bfec6eadb77c6178818940b131d30e60934dab3debb199'),
 'kpop/photo-bts-20261204-1.jpg': ('https://pbs.twimg.com/media/HYqRQqMbAAA6crG.jpg',
                                   'fe09eb22fc2509a532f17d0019d9752e294b48ab494547233f41509fc086ba9e'),
 'kpop/photo-le-sserafim-20261125-1.jpg': ('https://pbs.twimg.com/media/HX4utoeaMAAcFRW.jpg',
                                           'db5dbea7dd64bd3c32d1241d7442f8382cfd80998e0c98858ec185fe4752374e'),
 'kpop/photo-le-sserafim-20261125-2.jpg': ('https://pbs.twimg.com/media/HX4utobbgAArfiM.jpg',
                                           '05d4dd169865c444758984808fe482757ae4e7e5c606141b8854e3c4ac405652'),
 'kpop/photo-le-sserafim-20261125-3.jpg': ('https://pbs.twimg.com/media/HX4utoWbUAA__l_.jpg',
                                           '7f9f46c0b21286c66dcf74987c0620ba6040ea90a7c5a63bbec4e41e1cd98526'),
 'kpop/photo-enhypen-20261120-1.jpg': ('https://pbs.twimg.com/media/HXeo_vPaMAA74I4.jpg',
                                       '305196c3bbad338610ef1f11220a48fffa9de8fc2d568a2b1444ea24946caf4a'),
 'kpop/photo-enhypen-20261120-2.jpg': ('https://pbs.twimg.com/media/HXeo_vUagAA1oFh.jpg',
                                       'a5c67b10ea96680a8c6ab29c3285c273a8460e9f66c7fcdd050b86702c1ef16c'),
 'kpop/photo-enhypen-20261120-3.jpg': ('https://pbs.twimg.com/media/HXeo_vObUAAnl1j.jpg',
                                       '0d431885b4810e393ef81c6dc153755fa20e5920e3ab1036e5d6bef6e234bbe6'),
 'kpop/photo-ive-20261126-1.jpg': ('https://pbs.twimg.com/media/HX8itC8aMAALlRu.jpg',
                                   '2f6e5c474528203cd37442e0ca38365eea9fb372cc6a92fe178bc7e58e56658f'),
 'kpop/photo-ive-20261126-2.jpg': ('https://pbs.twimg.com/media/HX8itDDbIAAMJxs.jpg',
                                   '8a643185c15292da5172df01ec0245bfe281efa0ffd0f1611b9162c40f7e19c3'),
 'kpop/photo-ive-20261126-3.jpg': ('https://pbs.twimg.com/media/HX8itDDa8AAsCGt.jpg',
                                   'ccd659df951628f33b9b83adc0aca1dd80415467599c71570ab766c24cb591e9'),
 'kpop/photo-aespa-20261104-1.jpg': ('https://pbs.twimg.com/media/HWGWtgda8AApUQt.jpg',
                                     '96ad29fe6ac514dff3ad2319f935b04dec806ad89cec2f441cba8e43baa4ac53'),
 'kpop/photo-seventeen-20261111-1.jpg': ('https://pbs.twimg.com/media/HWvUwxxacAAeDKE.jpg',
                                         'b751fdb48702cf2da170769630fee990ece91d571ddf3cdf97632074cfd51377')}
SHOTS = {'illit': ['20261209', ['kpop/photo-illit-20261209-1.jpg', 'kpop/photo-illit-20261209-2.jpg', 'kpop/photo-illit-20261209-3.jpg']],
 'nct-wish': ['20261212',
              ['kpop/photo-nct-wish-20261212-1.jpg', 'kpop/photo-nct-wish-20261212-2.jpg', 'kpop/photo-nct-wish-20261212-3.jpg']],
 'ald1': ['20261204', ['kpop/photo-ald1-20261204-1.jpg', 'kpop/photo-ald1-20261204-2.jpg']],
 'bts': ['20261204', ['kpop/photo-bts-20261204-1.jpg']],
 'le-sserafim': ['20261125',
                 ['kpop/photo-le-sserafim-20261125-1.jpg',
                  'kpop/photo-le-sserafim-20261125-2.jpg',
                  'kpop/photo-le-sserafim-20261125-3.jpg']],
 'enhypen': ['20261120',
             ['kpop/photo-enhypen-20261120-1.jpg', 'kpop/photo-enhypen-20261120-2.jpg', 'kpop/photo-enhypen-20261120-3.jpg']],
 'ive': ['20261126', ['kpop/photo-ive-20261126-1.jpg', 'kpop/photo-ive-20261126-2.jpg', 'kpop/photo-ive-20261126-3.jpg']],
 'aespa': ['20261104', ['kpop/photo-aespa-20261104-1.jpg']],
 'seventeen': ['20261111', ['kpop/photo-seventeen-20261111-1.jpg']]}
SCENE = {'shop': [['img/store-shinokubo-2.jpg',
           ('PNCA新大久保店のトレカホルダー売り場。写真は売り場の一例です。',
            'Photocard holders at PNCA Shin-Okubo. Display example.',
            'PNCA 新大久保店的卡套陳列範例。',
            'PNCA 신오쿠보점 포카 홀더 진열 예시예요.')]],
 'holder': [['img/item-holder-1.jpg',
             ('PNCAのトレカホルダーにカードを入れた例。中のカードは使用イメージです。',
              'PNCA holders with example cards. The cards show how they fit.',
              'PNCA 卡套使用示意，內卡為展示範例。',
              'PNCA 홀더에 포카를 넣은 사용 예시예요.')],
            ['img/item-holder-2.jpg',
             ('空のホルダーで、窓の形と縁の幅を確認', 'Empty holders showing the frame and window', '空卡套的開窗形狀和邊框', '빈 홀더의 창 모양과 테두리')],
            ['img/store-shinokubo-2.jpg',
             ('PNCA新大久保店のトレカホルダー売り場。写真は売り場の一例です。',
              'Photocard holders at PNCA Shin-Okubo. Display example.',
              'PNCA 新大久保店的卡套陳列範例。',
              'PNCA 신오쿠보점 포카 홀더 진열 예시예요.')]],
 'case': [['img/item-holder-2.jpg',
           ('空のホルダーで、窓の形と縁の幅を確認', 'Empty holders showing the frame and window', '空卡套的開窗形狀和邊框', '빈 홀더의 창 모양과 테두리')],
          ['img/item-holder-1.jpg',
           ('PNCAのトレカホルダーにカードを入れた例。中のカードは使用イメージです。',
            'PNCA holders with example cards. The cards show how they fit.',
            'PNCA 卡套使用示意，內卡為展示範例。',
            'PNCA 홀더에 포카를 넣은 사용 예시예요.')]],
 'tokyo': [['img/store-shinokubo-4.jpg', ('新大久保店のカウンター', 'Shin-Okubo shop counter', '新大久保店櫃檯', '신오쿠보점 카운터')],
           ['img/store-shinokubo-2.jpg',
            ('PNCA新大久保店のトレカホルダー売り場。写真は売り場の一例です。',
             'Photocard holders at PNCA Shin-Okubo. Display example.',
             'PNCA 新大久保店的卡套陳列範例。',
             'PNCA 신오쿠보점 포카 홀더 진열 예시예요.')],
           ['img/store-shinokubo-1.jpg',
            ('新大久保店の推し活グッズ売り場。陳列は時期によって変わります。',
             'Accessory display at Shin-Okubo. Selection varies.',
             '新大久保店的周邊展示，陳列隨時間改變。',
             '신오쿠보점 굿즈 진열 예시입니다. 시기에 따라 달라져요.')]],
 'osaka': [['img/store-shinsaibashi-4.jpg',
            ('北堀江にある心斎橋店の入口', 'Shinsaibashi entrance in Kitahorie', '北堀江的心齋橋店入口', '기타호리에에 있는 신사이바시점 입구')],
           ['img/store-shinsaibashi-1.jpg', ('心斎橋店の店内と陳列の一例', 'Inside the Shinsaibashi shop', '心齋橋店店內展示範例', '신사이바시점 내부 진열 예시')]],
 'goods': [['img/store-shinokubo-1.jpg',
            ('新大久保店の推し活グッズ売り場。陳列は時期によって変わります。',
             'Accessory display at Shin-Okubo. Selection varies.',
             '新大久保店的周邊展示，陳列隨時間改變。',
             '신오쿠보점 굿즈 진열 예시입니다. 시기에 따라 달라져요.')]],
 'names': [['img/item-nametag-2.jpg',
            ('PNCAのネームタグ用パーツ。名前のつづりをメモして選ぶと便利です。',
             'PNCA name tag pieces. Save the spelling you want on your phone.',
             'PNCA 姓名吊牌配件，事先記下想要的拼法。',
             'PNCA 네임 태그 부품이에요. 원하는 철자를 적어 오세요.')]],
 'skz': [['img/item-skzoo.jpg',
          ('PNCAで紹介したSKZOOのぬいぐるみ。トレカの絵柄や現在庫は下の価格表からは分かりません。',
           'SKZOO plush toys featured by PNCA. Prices below are for photocards only.',
           'PNCA 展示的 SKZOO 娃娃，下方售價僅供小卡參考。',
           'PNCA의 SKZOO 인형 소개 사진입니다. 아래 가격은 포카 기준이에요.')]],
 'ask': [['img/store-shinokubo-4.jpg', ('新大久保店のカウンター', 'Shin-Okubo shop counter', '新大久保店櫃檯', '신오쿠보점 카운터')]],
 'frame': [['img/item-holder-2.jpg',
            ('空のホルダーで、窓の形と縁の幅を確認', 'Empty holders showing the frame and window', '空卡套的開窗形狀和邊框', '빈 홀더의 창 모양과 테두리')]],
 'osaka-floor': [['img/store-shinsaibashi-1.jpg',
                  ('心斎橋店の店内と陳列の一例', 'Inside the Shinsaibashi shop', '心齋橋店店內展示範例', '신사이바시점 내부 진열 예시')]],
 'tokyo-floor': [['img/store-shinokubo-2.jpg',
                  ('PNCA新大久保店のトレカホルダー売り場。写真は売り場の一例です。',
                   'Photocard holders at PNCA Shin-Okubo. Display example.',
                   'PNCA 新大久保店的卡套陳列範例。',
                   'PNCA 신오쿠보점 포카 홀더 진열 예시예요.')],
                 ['img/store-shinokubo-4.jpg', ('新大久保店のカウンター', 'Shin-Okubo shop counter', '新大久保店櫃檯', '신오쿠보점 카운터')],
                 ['img/store-shinokubo-1.jpg',
                  ('新大久保店の推し活グッズ売り場。陳列は時期によって変わります。',
                   'Accessory display at Shin-Okubo. Selection varies.',
                   '新大久保店的周邊展示，陳列隨時間改變。',
                   '신오쿠보점 굿즈 진열 예시입니다. 시기에 따라 달라져요.')]]}
FIELD = {'stray-kids': 'skz',
 'ateez': 'tokyo-floor',
 'txt': 'goods',
 'twice': 'shop',
 'treasure': 'goods',
 'boynextdoor': 'shop',
 'riize': 'holder',
 'tws': 'case',
 'cortis': 'case',
 'nct-dream': 'shop',
 'nct-127': 'goods',
 'asking-for-a-card': 'ask',
 'shin-okubo-stations': 'tokyo',
 'osaka-stations': 'osaka',
 'album-or-bonus': 'goods',
 'sleeve-fit': 'case',
 'matching-the-back': 'frame',
 'japanese-price-tags': 'ask',
 'gift-check': 'names',
 'postcard-or-photocard': 'case',
 'nine-pocket-planner': 'shop',
 'shop-calendar': 'tokyo',
 'tokyo-store-choice': 'tokyo-floor',
 'photo-booth-or-card': 'holder',
 'travel-packing': 'case',
 'condition-vocabulary': 'frame',
 'buy-or-sell-signs': 'ask',
 'osaka-three-card-budget': 'osaka',
 'unit-or-two-cards': 'skz'}
EXTRA_CSS = '''
:root{--ink:#121d40;--blue:#213ccc;--line:#d9dfee;--leaf:#dcff71;--paper:#fafaf8}
body{background:var(--paper);letter-spacing:.005em}header,.nav,main,footer{max-width:1020px}.nav{border-top:1px solid #dce0eb}
.story{display:grid;grid-template-columns:1.14fr 1fr;align-items:center;gap:clamp(16px,3.5vw,46px);padding:26px 0 20px}
.eyebrow{font-weight:800;letter-spacing:.08em;font-size:12px;line-height:1.65;color:#3349bc}
.story h1,.mast h1{padding:12px 0 8px;font-size:clamp(28px,3.5vw,43px);line-height:1.35;letter-spacing:-.035em;color:var(--ink);text-wrap:pretty}
.story p,.mast p,.edition p:not(.small){font-size:clamp(16px,1.45vw,18px);line-height:1.87;margin:6px 0 14px;color:#354161}
.eyebrow time{color:#596483;letter-spacing:.03em}.story figure{margin:0}.photolink{display:block;border-radius:20px;background:#e7e9ed;position:relative;overflow:hidden}.photolink img{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:contain}.photolink span{position:absolute;right:12px;bottom:12px;display:grid;place-items:center;border-radius:50%;width:42px;height:42px;font-size:22px;background:#fff;color:var(--ink);box-shadow:0 1px 7px #13184222}.story figcaption,.morephotos figcaption{position:static;background:transparent;color:#556277;padding:9px 0 0;line-height:1.55;font-size:12px;text-align:left;border:0}
.sale{padding-top:6px}.sale div{background:#eaf0ff;display:inline-block;border-radius:16px;padding:14px 20px;color:#1b3298;font-size:14px;font-weight:650}.sale small{display:block;color:#344c99;font-size:13px}.sale strong{font-weight:750;color:#172fbb;font-size:32px;line-height:1.36;letter-spacing:-.04em}
.toc{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 20px}.toc a{padding:10px 16px;border-radius:30px;color:#1a2e8e;background:#e7ecff;font-size:14px;font-weight:720;text-decoration:none}.toc a:first-child{background:var(--blue);color:white}.toc a:hover,.toc a:focus-visible{background:var(--ink);color:white}
.edition{padding:clamp(20px,4.5vw,45px)}.edition h2{margin:8px 0 16px}.edition dl{margin:19px 0;border-top:1px solid var(--line)}.edition dl div{display:flex;gap:12px;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line);padding:14px 0;font-weight:730}.edition dd{margin:0;text-align:right;color:#2037ac}.edition a{font-size:14px;font-weight:650}.edition .small{margin-bottom:0;line-height:1.7}
.morephotos>div,.visits{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(225px,100%),1fr));gap:16px;margin-top:14px}
.morephotos>div{grid-template-columns:repeat(2,minmax(0,1fr))}.morephotos figure:only-child{grid-column:1/-1;max-width:530px}.morephotos .photolink{border-radius:14px}.morephotos .photolink span{width:28px;height:28px;right:8px;bottom:8px;font-size:15px}
.shopvoice{background:#edf1ff;color:#263772}.shopvoice .phrase{margin:10px 0;border:none;background:transparent;padding:0;font-size:clamp(17px,2.3vw,21px);font-weight:680;color:var(--ink);line-height:1.7}
.visits aside{border:1px solid var(--line);border-radius:15px;padding:15px;min-width:0}.visits img{aspect-ratio:2.3;object-fit:cover;width:100%;display:block;border-radius:10px;margin-bottom:12px}.visits a{font-size:15px}.visits b{font-size:18px}.visits p{margin:6px 0}.visits .tabs{margin-top:14px;gap:12px}.visits .tabs a{font-size:14px}
.mast{margin:14px 0 20px}.mast h1{padding-block:6px}.focus{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));margin:0 0 22px}.focus a{border-radius:18px;background:white;border:1px solid var(--line);overflow:hidden;font-size:18px;text-decoration:none;display:flex;flex-direction:column}.focus a:hover{border-color:var(--blue)}.focus b{padding:14px 15px;display:block}.focus img{width:100%;height:auto;display:block;aspect-ratio:1;object-fit:cover}.guide-row{clear:both;display:flow-root}.guide-row img{float:left;aspect-ratio:1;object-fit:cover;width:clamp(84px,14vw,126px);height:auto;margin-right:17px;border-radius:13px}.guide-row small{line-height:1.55}
@media(max-width:740px){.story{display:block;padding:4px 0 15px}.story .lede{display:contents}.story{display:flex;flex-direction:column;align-items:stretch;gap:0}.story .eyebrow{order:-3}.story h1{order:-2;font-size:clamp(23px,6.35vw,30px);line-height:1.38;padding:9px 0 14px}.story figure{order:-1;margin:0 0 10px}.story p{line-height:1.78}.story .sale{padding-top:0}.sale div{width:100%;padding:12px 16px}.photolink{border-radius:16px}.focus{grid-template-columns:1fr 1fr;gap:9px}.focus b{font-size:15px;padding:11px}.toc{gap:6px}.toc a{font-size:13px;padding:9px 12px}.visits{grid-template-columns:1fr}.morephotos>div{gap:8px}.morephotos figcaption{font-size:11px}.edition dl div{font-size:14px}.guide-row img{width:82px;margin-right:14px}.mast{margin:4px 0 16px}.mast h1{font-size:26px}.mast p{font-size:15px}.visits aside{padding:12px}.edition{padding:18px}.story figcaption{font-size:12px}}
'''
from pathlib import Path
import hashlib,base64
def load_photos():
    # Store photographs supplied by PNCA. Match their unmodified JPEG bytes before publishing.
    missing={}
    for key,value in ASSETS.items():
        p=Path(key)
        need(not p.is_symlink() and re.fullmatch(r'kpop/photo-[a-z0-9-]+[.]jpg',key),'image path')
        if p.exists():need(hashlib.sha256(p.read_bytes()).hexdigest()==value[1],key+' changed')
        else:missing[key]=value[1]
    if not missing:return {}
    photos={}
    for package in sorted(ROOT.glob('pnca-photos-20261229*.b64')):
        need(package.is_file() and not package.is_symlink(),'photo bundle')
        for part in package.read_text('ascii').split('[')[1:]:
            name,separate,encoded=part.partition(']\n')
            need(name in ASSETS and separate and name not in photos,'invalid image entry')
            data=base64.b64decode(encoded.replace('\n',''),validate=True)
            need(data[:3]==bytes.fromhex('ffd8ff') and hashlib.sha256(data).hexdigest()==ASSETS[name][1],'photo verification failed for '+name)
            photos[name]=data
    need(set(photos)==set(ASSETS),'original PNCA photos missing')
    return {key:photos[key] for key in missing}

# Product examples use original store photos. Edition details are verified independently.
def viewcopy(it,lang):
    title,summary,*body=it['copy'][lang]
    slug=it['slug']
    tip=NOTES.get(slug)
    if not tip:return title,summary,body
    t=choose(lang)
    section=tip['guide'][lang].split('|')
    if lang=='ja':
        name=it['group'] if slug!='txt' else 'TXT'
        title={
        'illit':'新大久保でILLITのトレカを探す｜ウォンヒの「時よ止まれ」は何盤？',
        'stray-kids':'スキズのトレカを新大久保で探す｜Hollowの店舗特典A・B・Cの違い',
        'ateez':'新大久保のATEEZトレカ｜サンの「Ashes to Light」を品番で見分ける',
        'ive':'IVEのトレカを新大久保で探す｜「Be Alright」の2つのサイズ',
        'nct-wish':'NCT WISHのトレカを新大久保で探す｜WISHFULのケミトレカ',
        }.get(slug,name+'のトレカを新大久保で探す｜'+tip['release']+'の見分け方')
    price=tip['price'][0]
    if price:
        v=f'{price:,}'
        summary=t(f"新大久保店で販売した{it['group']}の中古トレカは1枚あたり中央値{v}円。",f"The median price of a pre-owned {it['group']} photocard at our Shin-Okubo shop was ¥{v}. ",f"新大久保店售出的 {it['group']} 二手小卡，每張售價中位數為 {v} 日圓。",f"신오쿠보점에서 판매한 {it['group']} 중고 포카의 한 장당 가격 중앙값은 {v}엔이었어요. ")+it['period']+'　'+section[0]
    else:summary=section[1]
    return title,summary,body
def morepics(it,lang):
    t=choose(lang)
    s=it['slug']
    shots=SHOTS.get(s)
    if shots:
        date,items=shots
        d=date[0:4]+'.'+date[4:6]+'.'+date[6:]
        g=it['group']
        label=t(f'新大久保店の{g}トレカ入荷例',f'{g} cards at our Shin-Okubo shop',f'新大久保店的 {g} 小卡到貨紀錄',f'신오쿠보점 {g} 포카 입고 기록')
        return [(x,label+'  ·  '+d) for x in items]
    key=it.get('visual') or FIELD.get(s,'shop')
    if key not in SCENE:key='shop'
    return [(k,t(*v))for k,v in SCENE[key]]
def picture(it,lang,n,hero=False):
    t=choose(lang)
    shots=morepics(it,lang)
    file,label=shots[n]
    file='/'+file
    i=str(n+1)
    load='fetchpriority="high"' if hero else 'loading="lazy"'
    alt=label+(f'  {i}/{len(shots)}' if len(shots)>1 else '')
    return f'<a class="photolink" href="{file}" aria-label="{e(alt)} · {t("拡大","Full photo","放大","확대")}" target="_blank" rel="noopener"><img {load} decoding="async" width="800" height="800" alt="{e(alt)}" src="{file}"><span aria-hidden="true">↗</span></a>'
def cover(it,lang,title,lead):
    t=choose(lang)
    grp=it.get('group')
    sl=it['slug']
    pictures=morepics(it,lang)
    cap=pictures[0][1]
    if sl in SHOTS:
        cap+='　'+t('現時点の在庫や、下の表の絵柄を示すものではありません。','Past arrival. The prices below do not identify the cards shown.','為過往到貨圖片，與下方售價並非一一對應。','과거 입고 사진이며 아래 판매가와 개별적으로 연결되지 않아요.')
    tag=t('新大久保店','Shin-Okubo','新大久保店','신오쿠보점') if grp else t('買い物ガイド','Shopping guide','購物指南','쇼핑 가이드')
    d=it['date']
    sub=''
    info=NOTES.get(sl)
    if info:
        value=info['price'][0]
        if value:
            number=f'¥{value:,}'
            sub=f'<div class="sale"><div><small>{t("新大久保店・中古トレカ1枚の販売価格","Shin-Okubo · pre-owned card","新大久保店・二手單卡售價","신오쿠보점 중고 포카 한 장")}</small><strong>{number}</strong> {t("（中央値・税込）","median, tax incl.","中位數・含稅","중앙값 · 세금 포함")}<small>{e(it["period"])}</small></div></div>'
        intro=info['guide'][lang].split('|')[1]
        if sl=='illit':intro=t('ウォンヒとイロハのソロを探すなら、ユニット盤はB。手元の写真から、盤の違いと新大久保店での販売例を見比べられます。','For WONHEE and IROHA solo cards from the unit editions of Toki yo Tomare, start with B. Browse the shop photos and compare past prices by member.','想找《時よ止まれ》分隊版的 WONHEE 或 IROHA 單人卡，先看 B 版。可對照到貨照片與不同成員的過往售價。','유닛반의 원희나 이로하 개인 포카를 찾으시면 B를 확인하세요. 신오쿠보점의 입고 사진과 멤버별 과거 가격을 모았어요.')
        elif sl=='stray-kids':intro=t('「リノのB」と頼まれたら、CDの盤名か特典の絵柄かを確認。タワレコ、HMV、Sony Music Shopで違う3つの特典を見比べます。','Looking for Lee Know B? Check whether B refers to the CD edition or the store bonus. Here is how the three Japanese retailers differ.','想找 Lee Know 的 B？先分清是唱片版本還是店舖特典，下面整理三家店的圖案代號。','리노 B를 찾는다면 음반 버전인지 매장 특전 도안인지 먼저 확인해 보세요. 일본 세 매장의 특전을 구분하는 방법이에요.')
        else:intro=info['guide'][lang].split('|')[0]+' '+t('絵柄を探す手がかりと、メンバー別の過去の販売価格をまとめました。','Match a version and check past prices by member.','對照版本與各成員過往的售價。','버전 구별법과 멤버별 과거 판매가를 확인해 보세요.')
    else:intro=lead
    jump=[('edition',t('見分け方','Identify a card','辨認版本','버전 확인'))] if info else []
    if grp:jump+=[('compare',t('販売例','Past prices','售價紀錄','판매 사례')),('ask',t('店頭メモ','Ask in store','日文備忘','매장 메모'))]
    jump.append(('visit',t('店舗・地図','Visit','分店','오시는 길')))
    nav=''.join(f'<a href="#{key}">{lab} ↓</a>' for key,lab in jump)
    return f'''<div class="story"><div class="lede"><div class="eyebrow">{tag}　／　<time datetime="{d}">{d.replace("-",".")}</time></div>
<h1>{e(title)}</h1><p>{e(intro)}</p>{sub}</div>
<figure>{picture(it,lang,0,True)}<figcaption>{e(cap)}</figcaption></figure></div>
<nav class="toc">{nav}</nav>'''
def edition(it,lang):
    x=NOTES.get(it['slug'])
    if not x:return ''
    t=choose(lang)
    head,first,last=x['guide'][lang].split('|')
    rows=''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in x['rows'])
    n=t('公式の商品情報を確認','Official release details','查看官方商品資訊','공식 상품 정보')
    rule=t('作品を見分けるための例です。掲載写真の収録作品や現在の在庫を示すものではありません。','Use this example to identify an edition. It does not attribute the shop photos to this release or confirm stock.','僅供辨識版本，並非上方圖片的作品鑑定或庫存資訊。','버전 구별을 위한 예시이며 위 사진의 수록 작품이나 현재 재고를 뜻하지 않아요.')
    return f'''<section id="edition" class="edition"><div class="eyebrow">RELEASE　/　{e(x["release"])}</div><h2>{e(head)}</h2><p>{e(first)}</p><dl>{rows}</dl><p>{e(last)}</p><a href="{e(x['url'])}" rel="noopener" target="_blank">{n} ↗</a><p class="small">{rule}</p></section>'''
def gallery(it,lang):
    pics=morepics(it,lang)
    if len(pics)<2:return ''
    t=choose(lang)
    label=t('入荷写真を拡大して見る','See the cards up close','放大查看到貨照片','입고 사진 확대') if it['slug'] in SHOTS else t('写真で見る','More photos','更多照片','사진 더 보기')
    return '<section class="morephotos"><h2>'+label+'</h2><div>'+''.join('<figure>'+picture(it,lang,i)+'<figcaption>'+e(pics[i][1])+'</figcaption></figure>' for i in range(1,len(pics)))+'</div></section>'
def ask_example(it,lang):
    record=NOTES.get(it['slug'])
    if not record:return ''
    t=choose(lang)
    head=t('この作品を店頭で聞くなら','Show this example to staff','在店裡可以這樣問','매장에서 이렇게 물어보세요')
    return f'<section class="shopvoice"><b>{head}</b><p class="phrase" lang="ja">{e(record["phrase"])}</p><span class="small">{e(record["release"])} · {t("欲しいメンバー名に置き換えて使えます。","Change the name or version as needed.","請更換成要找的成員或版本。","원하는 멤버나 버전으로 바꿔 주세요.")}</span></section>'
def visit(lang):
    t=choose(lang)
    walks=t('JR新大久保駅から徒歩約7分。西武新宿駅からなら約2分。','About 7 minutes from JR Shin-Okubo, or 2 from Seibu-Shinjuku.','JR 新大久保站步行約 7 分鐘，西武新宿站約 2 分鐘。','JR 신오쿠보역에서 도보 약 7분, 세이부신주쿠역에서 약 2분.'),t('西大橋駅から徒歩約2分、四ツ橋駅から約5分。','About 2 minutes from Nishi-Ohashi or 5 from Yotsubashi.','西大橋站步行約 2 分鐘，四橋站約 5 分鐘。','니시오하시역에서 도보 약 2분, 요쓰바시역에서 약 5분.')
    cards=''.join(f'<aside><a href="{url(s,lang)}"><img loading="lazy" alt="{caption(t,i)}" src="/img/{("store-shinokubo-4.jpg","store-shinsaibashi-4.jpg")[i]}"><b>{caption(t,i)} →</b></a><p>{walks[i]}</p><small lang="ja">{ADDRESS[i]}</small><div class="tabs"><a href="{url(s,lang)}">{t("営業時間を確認","Check hours","查看營業時間","영업시간 확인")}</a>{directions(t,i)}</div></aside>' for i,s in enumerate(SHOP))
    a=t('来店前に休業日と営業時間を確認','Check opening days before your trip','出發前先確認營業日期','방문 전 휴무일과 영업시간을 확인하세요')
    return f'<section id="visit"><h2>{a}</h2><div class="visits">{cards}</div></section>'
def hubcover(lang,items,title,intro):
    t=choose(lang)
    seen=set()
    rows=[]
    for it in reversed(items):
        if lang not in it['copy'] or it['slug'] not in SHOTS and it['slug']!='stray-kids':continue
        file=morepics(it,lang)[0][0]
        if file in seen:continue
        seen.add(file)
        rows.append(f'<a href="{url(it["slug"],lang)}"><img alt="" src="/{file}" width="400" height="400"><b>{e(it["group"])} ↗</b></a>')
        if len(rows)==4:break
    features='<div class="focus">'+''.join(rows)+'</div>' if rows else ''
    return f'<div class="mast"><span class="eyebrow">PNCA　/　K-POP</span><h1>{e(title)}</h1><p>{e(intro)}</p></div>{features}'+shops(lang)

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
    image=HOST+('/'+photo if isinstance(photo,str) else '/img/'+PHOTOS[photo])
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
    title,intro,paras=viewcopy(item,lang)
    group=item.get('group','')
    body=cover(item,lang,title,intro)+edition(item,lang)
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
        if slug not in NOTES: table+='<p class="feature">'+e(paras[0])+'</p>'
        else:table+='<p class="small">'+t('新大久保店の中央値は、対象期間の通常単品のうち1枚ごとの金額を特定できる販売分から計算。表の金額はその一部です。','The Tokyo median uses individual sales with a known per-card price. This table lists selected examples.','東京店的中位數採用可確認單張售價的單卡紀錄，表格只列出部分範例。','도쿄점 중앙값은 장당 가격이 확인된 낱장 판매 기준이며 표는 일부 예시예요.')+'</p>'
        table+='</section>'
        def select(k,ix):
            opts=''.join(f'<option value="{v}"'+(' selected' if j==ix else '')+f'>{e(m)}　¥{v:,}</option>' for j,(m,v) in enumerate(prices))
            return f'<label for="c{k}">'+t(f'{k}枚目',f'Card {k}',f'第 {k} 張',f'포카 {k}')+f'</label><select data-price id="c{k}">{opts}</select>'
        idx=next(j for j,v in enumerate(prices) if v[0]!=prices[0][0])
        total=prices[0][1]+prices[idx][1]
        calc=f'''<section><span class="over">02　/　BUDGET</span><h2>{t("新大久保で2枚選ぶなら","Pick two cards in Tokyo","在新大久保挑兩張","신오쿠보에서 두 장 고르기")}</h2>
<p>{t("販売例を2つ選ぶと合計を試せます。同時に購入できるとは限りません。","Try two past prices to plan your budget. The two cards may not be available together.","選兩筆過往售價試算總額，不代表兩張卡同時有貨。","과거 판매 사례 두 가지를 골라 예산을 계산해 보세요. 두 장이 동시에 판매 중이라는 뜻은 아닙니다.")}</p>
{select(1,0)}{select(2,idx)}<div class="total"><b>{t("合計","Total","合計","합계")}</b><output id="sum" aria-live="polite">¥{total:,}</output></div></section>'''
        body+=table+gallery(item,lang)+ask_example(item,lang)+'<div id="ask" class="two">'+calc+memo(t,[group],members)+'</div>'
    else:
        for j,(head,para) in enumerate(zip(paras[::2],paras[1::2]),1):
            body+=f'<section><span class="over">0{j}　/　SHOPPING GUIDE</span><h2>{e(head)}</h2><p class="feature">{e(para)}</p></section>'
        body+='<section class="pale"><h2>'+t('こんなときのひと言','Show this sentence in the shop','到店可以這樣問','직원에게 이렇게 물어보세요')+'</h2><p class="phrase" lang="ja">'+e(item['phrase'])+'</p>'
        if lang!='ja': body+='<p>'+e(item['meaning'][lang])+'</p>'
        body+='</section>'
    if not group:body+=gallery(item,lang)
    return common(slug,lang,item['copy'],title,intro,body+visit(lang),day,photo=morepics(item,lang)[0][0])
def hub(lang,items):
    t=choose(lang)
    title=t('東京・大阪でK-POPのトレカを探す','K-pop photocard shopping in Tokyo and Osaka','東京、大阪 K-pop 小卡購物指南','도쿄·오사카 K팝 포카 쇼핑 가이드')
    intro=t('新大久保と心斎橋の行き方、グループごとの販売価格例、トレカの選び方をまとめました。','Find our shops in Shin-Okubo and Shinsaibashi, compare past prices and use Japanese shopping phrases in store.','查詢新大久保和心齋橋的店址、各團過往小卡售價，還有到店出示的日文詢問卡。','신오쿠보와 신사이바시 매장 위치, 그룹별 포카 판매 사례와 매장에서 쓸 수 있는 일본어 메모를 확인하세요.')
    body=hubcover(lang,items,title,intro)
    use=[it for it in items if lang in it['copy']]
    groups=sorted((it for it in use if it.get('group')),key=lambda it:it['group'].casefold())
    if groups:
        body+='<section><span class="over">PHOTOCARDS</span><h2>'+t('グループから選ぶ','Find a group','依團體查詢','그룹별로 찾기')+'</h2><div class="jump">'
        body+=''.join(f'<a href="{url(g["slug"],lang)}">{e(g["group"])}</a>' for g in groups)+'</div></section>'
    if use:
        body+='<section><span class="over">GUIDES</span><h2>'+t('新着記事','Latest guides','最新文章','새 글')+'</h2><br>'
        for it in reversed(use):
            a,b,_=viewcopy(it,lang)
            file=morepics(it,lang)[0][0]
            body+=f'<a class="guide-row" href="{url(it["slug"],lang)}"><img loading="lazy" width="180" height="180" alt="" src="/{file}"><time datetime="{it["date"]}">{it["date"]}</time><b>{e(a)} →</b><small>{e(b)}</small></a>'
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
        visual=it.get('visual')
        if visual:
            need(visual in SCENE and not it.get('group'),slug+' visual')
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
            need((set(it)-{'visual'})=={'date','slug','copy','phrase','meaning'} and len(it['phrase'])>=8 and set(it['meaning'])==set(c)-{'ja'},slug)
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
                need(digest(Path(p).read_text())==known[p],p+' manually edited')
                if digest(text)!=known[p]:
                    need(not previous.get('photo_edition') and OLD_EDITION.get(p)==known[p],p+' published content changed')
                    stage(p,text)
            else:
                need(not Path(p).exists() and HOST+'/'+p not in oldlinks,p+' exists')
                stage(p,text)
            if it['date']==day or p in new:check.add(p)
    generated={'kpop/guide.css':(ROOT/'pnca-kpop.css').read_text()+EXTRA_CSS,'kpop/guide.js':(ROOT/'pnca-kpop.js').read_text()}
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
    images=load_photos()
    out.update(images)
    check.update(images)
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
            need(x.netloc in ('','pnca.co.jp','www.google.com','www.instagram.com') or x.geturl() in {a['url'] for a in NOTES.values()},p+' external path')
            if x.netloc not in ('','pnca.co.jp') or not x.path:continue
            dest=x.path.lstrip('/')+('index.html' if x.path.endswith('/') else '')
            need(dest in out or Path(dest).is_file(),p+' -> '+dest)
    if out:
        state={'day':day,'photo_edition':1,'pages':{**known,**{p:digest(out[p]) for p in out if p in due}},'shared':{p:digest(txt) for p,txt in generated.items()}}
        stage(str(STATE),json.dumps(state,sort_keys=True,indent=2)+'\n')
    for p in out:
        need(p in ASSETS or p in ('sitemap.xml','index.html',str(STATE)) or re.fullmatch('kpop/[a-z0-9-]+[.](html|css|js)',p),p)
    print('Daily edition',day,'new',len(new),'total',len(due),'remaining',len(future),'changed',len(out))
    if save:
        DIR.mkdir(exist_ok=True)
        for p,text in out.items():
            if p in ASSETS:Path(p).write_bytes(text)
            else:Path(p).write_text(text)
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
