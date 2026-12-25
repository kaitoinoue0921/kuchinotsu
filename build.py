# 使い方: python3 build.py → index.html などを書き出す
import json,html
SRC=[
("長崎税関・大牟田市・南島原市「旧口之津税関支署と旧三池税関支署」","https://www.customs.go.jp/zeikan/project/yukari_kuchinotsu_miike.pdf"),
("観光庁 多言語解説文データベース「南蛮船来航の地」","https://www.mlit.go.jp/tagengo-db/common/001644491.pdf"),
("島原半島公式観光サイト「南蛮船来航の地」","https://www.shimakanren.com/spot/detail_10043.html"),
("島原半島公式観光サイト「口之津歴史民俗資料館（本館・分館）」","https://www.shimakanren.com/spot/detail_10042.html"),
("南島原ひまわり観光協会「口之津灯台」","https://himawari-kankou.jp/learn/000531.php"),
("ニッポン旅マガジン「口之津灯台」","https://tabi-mag.jp/ns0227/"),
("口之津・ふるさとよもやまばなし「与論長屋」","https://jigemon.com/yomoyama/yoronnagaya/"),
("島原半島公式観光サイト「口之津港ターミナルビル」","https://www.shimakanren.com/spot/detail_10209.html"),
("島原半島公式観光サイト「あこう群落」","https://www.shimakanren.com/spot/detail_10363.html"),
("島原半島公式観光サイト「早崎玄武岩」","https://www.shimakanren.com/spot/detail_10082.html"),
("島原半島公式観光サイト「瀬詰崎灯台」","https://www.shimakanren.com/spot/detail_10114.html"),
("島原半島公式観光サイト「白浜海水浴場・キャンプ場」","https://www.shimakanren.com/spot/detail_10040.html"),
("南島原市「公共施設等総合管理計画」（平成29年3月。町別の国勢調査人口）","https://www.city.minamishimabara.lg.jp/kiji0036331/3_6331_20171_up_remlrzj5.pdf"),
("南島原市「自治会別人口・世帯数」（令和8年3月末）","https://www.city.minamishimabara.lg.jp/kiji0035184/index.html"),
("ecitizen.jp 南島原市（国立社会保障・人口問題研究所 2018年3月推計を掲載）","https://ecitizen.jp/Population/City/42214"),
("くるくら「島原天草長島連絡道路」2026年11月12日","https://kurukura.jp/article/121684-20261112-120/"),
("長崎新聞「島原・天草・長島の架橋構想」2026年11月1日","https://www.nagasaki-np.co.jp/kijis/?kijiid=ac276ff39ff84582ae8fc144016e301b"),
("長崎新聞「自転車道路の活用模索へ」2026年11月4日","https://www.nagasaki-np.co.jp/kijis/?kijiid=ec53680828e448c8b52d4c457b8bf9cd"),
("南島原市「令和7年度 総合教育会議会議録」","https://www.city.minamishimabara.lg.jp/kiji00312205/3_12205_77838_up_88jwkig5.pdf"),
("ニッポン旅マガジン「南蛮船来航の地」","https://tabi-mag.jp/ns0229/"),
("南島原市「総合戦略評価指標（目標）一覧（令和7年度実績調査）」","https://www.city.minamishimabara.lg.jp/kiji0038781/3_8781_82957_up_m40npjuv.pdf"),
("南島原市「第Ⅱ期総合計画 後期基本計画（素案）」令和4年12月","https://www.city.minamishimabara.lg.jp/kiji00310171/3_10171_54930_up_7pasqdq7.pdf"),
("南島原市「市政報告（令和8年第1回市議会定例会）」","https://www.city.minamishimabara.lg.jp/kiji00312517/index.html"),
("鉄道プレスネット「島原鉄道廃線跡の自転車道」2024年6月26日","https://news.railway-pressnet.com/archives/65526"),
("南島原市教育委員会「小学校適正規模・適正配置実行計画」平成24年8月","https://www.city.minamishimabara.lg.jp/kyouiku/kiji0034653/3_4653_8792_up_482RAHU7%E5%8D%97%E5%B3%B6%E5%8E%9F%E5%B8%82%E7%AB%8B%E5%B0%8F%E5%AD%A6%E6%A0%A1%E9%81%A9%E6%AD%A3%E8%A6%8F%E6%A8%A1%EF%BD%A5%E9%81%A9%E6%AD%A3%E9%85%8D%E7%BD%AE%E4%BA%8B%E6%A5%AD%E5%AE%9F%E8%A1%8C%E8%A8%88%E7%94%BB.pdf"),
("南島原市「世帯数と推計人口」","https://www.city.minamishimabara.lg.jp/kiji0031645/index.html"),
("南島原市「総合計画・総合戦略」令和8年度 まち・ひと・しごと創生検討会議 会議結果報告書","https://www.city.minamishimabara.lg.jp/kiji0038781/index.html"),
]
def c(*n): return "".join(f'<sup><a href="sources.html#s{i}">[{i}]</a></sup>' for i in n)
NAV=[("index.html","地図"),("history.html","港の歴史"),("policy.html","市の政策"),("future.html","10年後"),("sources.html","出典")]
def page(f,title,desc,body,head="",main=True):
    nav="".join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in NAV)
    b=f"<main>{body}</main>" if main else body
    open(f,"w").write(f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="canonical" href="https://kaitoinoue0921.github.io/kuchinotsu/{'' if f=='index.html' else f}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><circle cx='16' cy='16' r='15' fill='%231f5f73'/><path d='M5 19q5.500-6 11 0t11 0' stroke='white' stroke-width='3' fill='none'/></svg>">
{head}<link rel="stylesheet" href="style.css"></head><body>
<header><a class="logo" href="index.html">口之津 港のあと、港のこれから</a><nav aria-label="ページ">{nav}</nav></header>
{b}
<footer>運営 井上凱斗。町や市の公式サイトではありません。誤りのご指摘や昔の話は<a href="https://kaitoinoue0921.github.io/contact/">お問い合わせ</a>へ。</footer>
</body></html>''')

# ---------- 写真 ----------
# ファイル名: (代替文, 説明, 撮影者, ライセンス, ライセンスURL, 元のページ)。自分で撮った写真は最後の3つを空にする
PH={
'ferry.jpg':('白と青の船体の島鉄フェリー', '口之津港の島鉄フェリー（2007年）', 'Shacho0822', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Shimatetsu_Ferry.JPG'),
'statue.jpg':('青空を背にした神父の胸像', '2012年10月撮影', 'shikabane taro', 'CC BY 3.0', 'https://creativecommons.org/licenses/by/3.0/', 'https://commons.wikimedia.org/wiki/File:%E3%82%A2%E3%83%AC%E3%83%83%E3%82%B5%E3%83%B3%E3%83%89%E3%83%AD%E3%83%BB%E3%83%B4%E3%82%A1%E3%83%AA%E3%83%8B%E3%83%A3%E3%83%BC%E3%83%8E,_Alessandro_Valignano_-_panoramio.jpg'),
'customs.jpg':('白い板張りに瓦屋根の旧税関庁舎', '2012年10月撮影', 'shikabane taro', 'CC BY 3.0', 'https://creativecommons.org/licenses/by/3.0/', 'https://commons.wikimedia.org/wiki/File:%E5%8F%A3%E4%B9%8B%E6%B4%A5%E6%AD%B4%E5%8F%B2%E6%B0%91%E4%BF%97%E8%B3%87%E6%96%99%E9%A4%A8_-_panoramio.jpg'),
'shirahama.jpg':('弧を描く砂浜と松林', '南から見た浜（2021年10月）', 'Hotaru2022', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/', 'https://commons.wikimedia.org/wiki/File:Shiramaha_Beach_in_Minamishimabara_from_south.jpg'),
'port-1912.jpg':('船が何隻も停泊する口之津の湾を高台から見た白黒写真', '明治期の口之津港の全景。1912年1月刊『日本写真帖』から。国立国会図書館所蔵', '田山宗尭 編', '著作権保護期間満了', 'https://dl.ndl.go.jp/pid/762376', 'https://commons.wikimedia.org/wiki/File:NDL-DC_762376_0108_0021crd-KuchinotsuZenkei.jpg'),
'old-terminal.jpg':('島鉄フェリーと書かれた2階建ての建物', '建て替わる前のフェリーターミナル（2007年）', 'Shacho0822', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Kuchinotsu_port.JPG'),
'station.jpg':('南蛮船来航の地 口之津駅と書かれた駅舎', '廃止前の口之津駅（2008年1月公開の写真）', 'Rsa', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Kuchinotsu_Station.JPG'),
'school.jpg':('草の茂る敷地に残る石の門柱と記念碑', '2005年に閉校した口之津第一小学校の跡（2024年12月）', 'Ackeyyama', 'CC0', 'https://creativecommons.org/publicdomain/zero/1.0/deed.ja', 'https://commons.wikimedia.org/wiki/File:Site_of_Kuchinotsu_Town_Daiichi_Elementary_School.jpg'),
}
def cap(f):
    a,d,w,l,lu,pg=PH[f]
    return f'{d}。撮影 {w}' if not pg else f'{d}。<a href="{pg}">{w}</a>、<a href="{lu}">{l}</a>'
def fig(f):
    return f'<figure class="ph"><img src="photos/{f}" alt="{PH[f][0]}" loading="lazy"><figcaption>{cap(f)}</figcaption></figure>'

# ---------- 場所 ----------
# photo: photos/ に置いたファイル名を書くと表示される
S=[
dict(id="terminal",photo="ferry.jpg",n="口之津港ターミナルビル",k="いまの港の入口",p=[32.6093,130.18582],t=["天草の鬼池港とを約30分で結ぶフェリーが発着します。2020年3月20日に開いた建物で、中に口之津歴史民俗資料館の本館、市役所の支所、売店、観光情報コーナーが入っています。","歩き始める前に本館を見ておくと、このあとの場所がつながって見えます。"],d=[("資料館","9:00〜17:00（入館16:30まで）"),("休み","月曜、12月29日〜1月3日"),("料金","一般200円、高校生150円、小中学生100円。分館と共通")],s=[8,4]),
dict(id="statue",photo="statue.jpg",n="ヴァリニャーノ神父像",k="1579年に来た巡察師",p=[32.61,130.18594],t=["イエズス会の巡察師ヴァリニャーノは1579年に口之津へ上陸し、日本各地の宣教師を集める会議の場所にこの港を選びました。","当時の口之津は、布教の方針が話し合われる町でした。"],d=[],s=[2]),
dict(id="nanban",n="南蛮船来航の地",k="いまは公園の中にある港の跡",p=[32.61257,130.18204],t=["開田公園の中に記念碑が立つ、長崎県の指定史跡です。1567年にポルトガル船3隻が入港し、1576年から1582年にかけても2隻ずつ4度来航したと伝わります。","碑が海から離れているのは、長い年月の埋め立てと開発で岸が動いたためです。一帯には唐人町という字名が残っています。"],d=[("行き方","ターミナルから約600m")],s=[3,2,20]),
dict(id="customs",photo="customs.jpg",n="旧長崎税関口之津支署",k="石炭の時代の税関",p=[32.60517,130.19578],t=["石炭の輸出が急増し、税関の仕事が追いつかなくなった1899年に新築された庁舎です。木造瓦葺き平屋の洋風建築で、1980年に国から払い下げを受け、いまは資料館の分館です。","敷地の与論館では、与論島から移り住んだ人々の長屋が縮小再現されています。"],d=[("見学","本館と共通の券。9:00〜17:00（入館16:30まで）"),("休み","月曜、12月29日〜1月3日")],s=[1,4]),
dict(id="light",n="口之津灯台",k="1880年に点灯",p=[32.60174,130.19734],t=["石炭船の出入りが増えた1880年に点灯した灯台です。白く塗られていますが、中身は八角形のレンガ造りです。設計者は分かっていません。","初代のレンズは資料館に残されています。"],d=[("注意","周辺の道は狭い農道です")],s=[5,6]),
dict(id="yoron",n="与論島民住居の跡",k="積み出しを担った人々の住まい",p=[32.60958,130.19614],t=["1898年の台風と干ばつ、疫病で飢饉になった与論島から、翌年、口之津へ集団移住が始まりました。石炭を船に積む仕事に就き、慣れない言葉と重い労働のなかで長屋に暮らしたと伝わります。"],d=[],s=[7,4]),
dict(id="shirahama",photo="shirahama.jpg",n="白浜海水浴場",k="白砂と松林",p=[32.60771,130.17521],t=["有明海と橘湾の境にある砂浜で、松林の中がキャンプ場になっています。2026年の海開きは7月18日から8月30日まででした。"],d=[],s=[12]),
dict(id="ako",n="あこう群落",k="海流が運んだ南の木",p=[32.59344,130.17608],t=["南方系の木、あこうが20本ほど群生し、高さ20mに達するものもあります。種が海流に運ばれて根付いたもののほか、防風や防潮のために植えられたものもあるとされています。"],d=[],s=[9]),
dict(id="sezume",n="瀬詰崎",k="島原半島の南の端",p=[32.59145,130.16864],t=["天草との間の早崎瀬戸を見下ろす岬で、灯台と展望台があります。潮の流れが速く、春の大潮のころには渦が見られることがあります。","足元の黒い岩は約430万年前の早崎玄武岩で、島原半島で最も古い岩石の一つです。"],d=[("注意","駐車スペースはありますが、道幅が狭い所です")],s=[11,10]),
]
for p in S:
    if p.get("photo"): p["alt"],p["cap"]=PH[p["photo"]][0],cap(p["photo"])
json.dump(S,open("spots.json","w"),ensure_ascii=False)
R=json.load(open("routes.json"))
page("index.html","口之津 港のあと、港のこれから｜歴史と町歩きの地図","長崎県南島原市口之津町の歴史と町歩きの地図。南蛮船、石炭の積み出し、与論島からの移住の跡を歩いてたどり、10年後の町を考えます。",'''
<div class="app"><div id="map" role="region" aria-label="口之津の地図"></div>
<div class="side" id="side"><div id="home">
<h1>海のそばの町を、歩いて読む</h1>
<p>島原半島の南の端にある口之津は、南蛮船と石炭船で二度にぎわい、二度とも港の役目を失いました。その跡は、いまも歩いて回れる範囲に残っています。</p>
<div class="modes" role="group" aria-label="歩くコース"><button data-r="port" aria-pressed="false">港をめぐる %s</button><button data-r="cape" aria-pressed="false">岬まで行く %s</button></div>
<p class="note" id="rnote" aria-live="polite">コースを選ぶと、道順が地図に出ます。</p>
<ol class="list" id="list"></ol>
<p>このあとは、<a href="history.html">港の歴史</a>、<a href="policy.html">市の政策</a>、<a href="future.html">10年後の口之津</a>へ。</p>
</div><div id="detail" class="detail" hidden></div></div></div>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>const S=%s,R=%s;</script><script src="map.js"></script>'''%(R["port_label"],R["cape_label"],json.dumps([{**s,"src":[[i,SRC[i-1][0],SRC[i-1][1]] for i in s["s"]]} for s in S],ensure_ascii=False),json.dumps(R,ensure_ascii=False)),
'<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">\n',main=False)

# ---------- 歴史 ----------
relay='''<figure><svg viewBox="0 0 640 210" role="img" aria-label="石炭の運び方の変化。1908年までは大牟田から小型船で約70km先の口之津へ運び、大型船に積み替えて海外へ。1908年からは三池港から直接海外へ。">
<g font-family="sans-serif" font-size="15" fill="#22282b"><text x="0" y="20" font-weight="600">1878年から</text><text x="0" y="128" font-weight="600">1908年から</text>
<g fill="#eef4f5" stroke="#1f5f73"><rect x="1" y="34" width="120" height="50" rx="4"/><rect x="261" y="34" width="120" height="50" rx="4" stroke="#a8452f" stroke-width="2.500"/><rect x="519" y="34" width="120" height="50" rx="4"/><rect x="1" y="142" width="120" height="50" rx="4"/><rect x="519" y="142" width="120" height="50" rx="4"/></g>
<g text-anchor="middle"><text x="61" y="64">大牟田</text><text x="321" y="64">口之津</text><text x="579" y="64">海外</text><text x="61" y="172">三池港</text><text x="579" y="172">海外</text><g font-size="13" fill="#5c676c"><text x="191" y="48">小型船で約70km</text><text x="450" y="48">大型船に積み替え</text><text x="320" y="156">大型船が港に入り、直接積む</text></g></g>
<g stroke="#1f5f73" stroke-width="2" fill="none"><path d="M128 60H252m-8-5 8 5-8 5M388 60H510m-8-5 8 5-8 5M128 168H510m-8-5 8 5-8 5"/></g></g></svg><figcaption>石炭の運び方。三池港ができると、口之津での積み替えが要らなくなりました。</figcaption></figure>'''
page("history.html","口之津の歴史｜南蛮船と石炭、二度栄えた港","長崎県口之津の港の歴史。1562年の開港、南蛮船、1878年からの三池炭の積み出し、与論島からの移住、三池港の開港後まで。",f'''
<h1>二度栄えた港</h1>
<p class="lead">口之津の歴史は、外から来た船が何を求めたかで大きく動いてきました。</p>
<div class="toc"><a href="#nanban">南蛮船の港（1562〜1582）</a><a href="#coal">石炭の港（1878〜1908）</a><a href="#yoron">与論島から来た人々（1899〜）</a><a href="#after">船が去ったあと</a></div>
<h2 id="nanban">南蛮船の港</h2>
<p>1562年、領主の有馬義貞がこの港を貿易のために開きました。翌年には宣教師アルメイダが教会を建て、1564年には布教の責任者トーレスが口之津を拠点に選びます。{c(2,20)}</p>
<p>1567年にポルトガル船3隻が入り、1576年、79年、80年、82年にも2隻ずつ来たと伝わります。{c(3)}長崎にポルトガル船が入るのは口之津より4年あとのことです。{c(1)}最初の来航を1562年とする資料もあり、年は一つに定まっていません。{c(2)}</p>
<p>1579年には巡察師ヴァリニャーノが上陸し、各地の宣教師を集めた会議を開きました。{c(2)}しかし1637年の島原・天草一揆のあと、幕府が鎖国の体制を固めると、港は表舞台から遠ざかります。{c(1)}</p>
<h2 id="coal">石炭の港</h2>
<p>約240年後の1878年、口之津は三池炭鉱の石炭の積出港に指定されました。炭鉱のある大牟田の海は遠浅で、一日に二度干潟になるため、大型船が入れなかったからです。{c(1)}</p>
{relay}
<p>1896年には開港の指定を受け、1899年に税関の新しい庁舎が建ちます。1906年には月10万トンという最高の輸出量を記録しました。{c(1)}</p>
{fig('port-1912.jpg')}
<p>その同じ時期に、大牟田では三池港の工事が進んでいました。積み替えの費用がかさみ、大型船に直接積める港が必要とされたのです。1908年に三池港が開くと、口之津の貿易は衰えていきました。{c(1)}</p>
<h2 id="yoron">与論島から来た人々</h2>
<p>にぎわいを支えたのは、石炭を船に積む人々でした。1898年、与論島は台風と干ばつと疫病で飢饉になります。人手を求める炭鉱の側と島の村長が話をまとめ、最初の募集に240人が応じました。{c(7)}集団移住は1899年に始まったとされます。{c(4)}</p>
<p>船で約9日かけて着いた人々は長屋に入り、言葉も習慣も違う土地で重い労働に就きました。1901年には村長自身も400人を率いて移り住んだと伝わります。{c(7)}総数は資料によって違うため、ここでは一つの数字に決めていません。</p>
<h2 id="after">船が去ったあと</h2>
<p>貿易の港ではなくなっても、税関の庁舎と灯台は残りました。庁舎は1980年に国から払い下げを受け、資料館として使われています。{c(4)}2008年には島原鉄道の口之津を通る区間が廃止され、{c(13)}2020年には新しいターミナルビルが開きました。{c(8)}</p>
<div class="pair">{fig('station.jpg')}{fig('old-terminal.jpg')}</div>
<p>二度のにぎわいは、どちらも町の外の事情で始まり、外の事情で終わっています。いまの町は何を目指してきたのか。<a href="policy.html">市の政策</a>に続きます。</p>''')

# ---------- 政策 ----------
ROWS=[("移住者","60人","98人","163%"),("外国人観光客（宿泊）","700人","4,173人","596%"),("そうめん出荷額","64億円","65億円","102%"),("民泊の利用者","3,000人","2,447人","82%"),("観光客","126万人","82万9千人","66%"),("生まれた子ども","280人","163人","59%"),("サテライトオフィスの誘致（累計）","3件","0件","0%")]
page("policy.html","南島原市の政策をふりかえる｜目標と結果","2006年の合併から20年、南島原市が立てた目標と実際の結果を、人口、学校、自転車道などについて市の資料で並べます。",f'''
<h1>市は何を目指し、どうなったか</h1>
<p class="lead">口之津町は2006年3月31日、周りの7つの町と合併して南島原市になりました。それから20年の目標と結果を、市の資料から並べます。前半は記録、最後の節がこのサイトの見方です。</p>
<div class="toc"><a href="#pop">人口の目標</a><a href="#score">2025年度の成績</a><a href="#school">小学校の統合</a><a href="#road">線路跡の自転車道</a><a href="#view">このサイトの見方</a></div>
<h2 id="pop">人口の目標</h2>
<p>市は合併のあと、人口の目標や見込みを何度も立て直してきました。</p>
<div class="scroll"><table><tr><th>立てた年</th><th>内容</th></tr>
<tr><td>2008年</td><td>2017年度に約45,900人と予想{c(13)}</td></tr>
<tr><td>2013年</td><td>2037年の目標を44,000人に設定{c(13)}</td></tr>
<tr><td>2015年</td><td>2060年に約30,000人を確保する{c(13)}</td></tr>
<tr><td>2022年</td><td>2060年に約25,000人を確保する（計画の素案）{c(22)}</td></tr></table></div>
<p>実際の人口は、2026年1月1日の推計で37,506人です。{c(26)}2037年の目標だった44,000人を、すでに下回っています。2018年に公表された国の推計を延ばすと、2060年は15,023人になります。{c(22)}</p>
<h2 id="score">2025年度の成績</h2>
<p>市は総合戦略の目標と実績を毎年公表しています。その中から7つを選びました。{c(21)}</p>
<div class="scroll"><table><tr><th>指標</th><th class="r">目標</th><th class="r">実績</th><th class="r">達成率</th></tr>{"".join(f'<tr><td>{a}</td><td class="r">{b}</td><td class="r">{d}</td><td class="r">{e}</td></tr>' for a,b,d,e in ROWS)}</table></div>
<p>移住者は3年続けて目標を超えました。一方、移住の98人に対して、生まれた子どもは163人で、目標の6割ほどです。</p>
<p>2026年8月の検討会議では、地元の学生に市内に残りたいかを尋ねる調査をしているかという質問に、市は、行っておらず状況を把握できていないと答えています。{c(27)}</p>
<h2 id="school">小学校の統合</h2>
<p>口之津では合併前の2005年3月に、3つの小学校が1つになりました。{c(25)}市全体でも統合が進み、合併した2006年度と比べて本校が12校、分校が4校減っています。2025年度の時点で残るのは本校13校、分校2校です。{c(19)}口之津小学校の児童は、2012年度には237人でした。{c(25)}</p>
{fig('school.jpg')}
<h2 id="road">線路跡の自転車道</h2>
<p>2008年に廃止された鉄道の跡を、市内32.1kmの自転車道にする事業です。初めは約35億円で、2023年度に全線が開く計画でした。{c(24,18)}</p>
<p>工事の遅れなどで予定は2度延び、いまは2027年度の全線開通を目指しています。事業費は70億円まで膨らむ見通しで、そのうち市の負担は約12億円です。2026年11月の時点で、断続的に26kmが使えます。{c(18)}</p>
<h2 id="view">このサイトの見方</h2>
<p>ここからは意見です。</p>
<p>移住者を増やす取り組みは、目標を超える結果を出しています。それでも人口の目標が下げられてきたのは、入ってくる人の数だけでは、亡くなる人と出ていく人の数に届かないからだと考えます。</p>
<p>だとすれば、問うべきことは二つあります。一つは、出ていく若い人に理由を聞いているか。もう一つは、人が減る前提で何を残すかを、減ってから決めるのではなく先に話しているかです。自転車道も、完成した長さではなく、口之津で降りて過ごす人が増えたかで評価したいと思います。</p>
<p>市の資料は、うまくいかなかった数字も公開しています。このページを作れたのはそのためです。次は<a href="future.html">10年後の口之津</a>です。</p>''')

# ---------- 10年後 ----------
D=[(1990,7866),(1995,7095),(2000,6872),(2005,6286),(2010,5791),(2015,5367)]
NOW=4247; LO=round(NOW*31219/38786,-2); HI=round(NOW*5367/6286,-2)
X=lambda y:50+(y-1990)*570/46
Y=lambda v:240-v*200/8000
pts=" ".join(f"{X(y):.0f},{Y(v):.0f}" for y,v in D)
g="".join(f'<line x1="50" x2="620" y1="{Y(v)}" y2="{Y(v)}" stroke="#d9dfe1"/><text x="42" y="{Y(v)+5}" text-anchor="end">{v:,}</text>' for v in(0,2000,4000,6000,8000))
g+="".join(f'<text x="{X(y):.0f}" y="262" text-anchor="middle">{y}</text>' for y in(1990,2000,2015,2026,2036))
chart=f'''<figure><svg viewBox="0 0 660 275" role="img" aria-label="口之津町の人口。1990年7,866人から2015年5,367人、2026年4,247人。2036年は約{LO:,.0f}〜{HI:,.0f}人と試算。"><g font-family="sans-serif" font-size="14" fill="#5c676c">{g}</g>
<polyline points="{pts}" fill="none" stroke="#1f5f73" stroke-width="3"/>{"".join(f'<circle cx="{X(y):.0f}" cy="{Y(v):.0f}" r="4" fill="#1f5f73"/>' for y,v in D)}
<path d="M{X(2026):.0f} {Y(NOW):.0f}L{X(2036):.0f} {Y(HI):.0f}V{Y(LO):.0f}Z" fill="#a8452f" opacity=".35"/><circle cx="{X(2026):.0f}" cy="{Y(NOW):.0f}" r="5" fill="#fff" stroke="#1f5f73" stroke-width="3"/>
<g font-family="sans-serif" font-size="15" fill="#22282b"><text x="{X(1990)+8:.0f}" y="{Y(7866)-8:.0f}">7,866</text><text x="{X(2015):.0f}" y="{Y(5367)-12:.0f}" text-anchor="middle">5,367</text><text x="{X(2026):.0f}" y="{Y(NOW)-14:.0f}" text-anchor="middle">4,247</text><text x="620" y="{Y(LO)+24:.0f}" text-anchor="end" fill="#a8452f">試算 {LO:,.0f}〜{HI:,.0f}</text></g></svg>
<figcaption>口之津町の人口。青い線は国勢調査、{c(13)}白丸は2026年3月末の市の集計、{c(14)}赤はこのサイトの試算です。調査の種類が違うため、線と白丸はつないでいません。</figcaption></figure>'''
def guess(t,a,b,o): return f'<div class="guess"><h3>{t}</h3><p>{a}</p><p><span class="k">そう考える理由</span>{b}</p><p><span class="k">外れるとしたら</span>{o}</p></div>'
page("future.html","10年後の口之津｜2036年の予想","2036年の口之津を、人口の実績と計画から予想します。出典のある事実と、このサイトの予想を分けて書いています。",f'''
<h1>10年後の口之津</h1>
<p class="lead">2026年12月25日に書いた、2036年の予想です。当たり外れを確かめられるように、日付を残し、あとから書き換えません。直したいことが出たら、日付をつけて書き足します。</p>
<nav class="toc" aria-label="目次"><a href="#now">いま分かっていること</a><a href="#guess">2036年の予想</a><a href="#fork">分かれ目</a><a href="#voice">あなたの予想と、昔の話を</a></nav>
<h2 id="now">いま分かっていること</h2>
<p>口之津町の人口は1990年の7,866人から、2015年には5,367人になりました。{c(13)}2026年3月末の市の集計では4,247人、2,301世帯です。{c(14)}1世帯あたり1.8人ほどになります。2015年の時点で65歳以上が4割を超え、市内の8つの町で最も高い割合でした。{c(13)}</p>
{chart}
<h2 id="guess">2036年の予想</h2>
<p>ここからはこのサイトの考えで、町や市の見解ではありません。</p>
{guess(f"町に暮らす人は{LO:,.0f}〜{HI:,.0f}人になる","いまの8割から8割5分ほどです。",f"低いほうは、南島原市全体の2025年から2035年の推計の減り方{c(15)}を当てはめた値です。高いほうは、口之津町の2005年から2015年の減り方が続いた場合の値です。","転入が増えるか、若い世代の流出が細れば上に外れます。病院や学校など暮らしの土台が欠ければ、下に外れます。")}
{guess("天草への橋はまだなく、フェリーが走っている","口之津と天草を結ぶ橋の構想は、2036年にも開通していないと考えます。",f"構想は事業化に至っていません。{c(16)}2026年10月に地元の団体が調査の再開を国に求めた段階です。{c(17)}","先に変わるとすれば橋の開通より、利用者や船員が減って便数が見直されるほうです。")}
{guess("線路の跡を自転車で走りに来る人がいる","島原鉄道の跡の自転車道は全線がつながり、口之津は海を渡る前後に立ち寄る場所になっていると考えます。",f"市は2027年度の全線開通を目指しています。{c(18)}口之津にはフェリーと、廃線跡の道の両方があります。","開通はこれまで2度延びています。通り過ぎるだけで、食べる所や泊まる所が残らない場合も外れです。")}
{guess("小中学校の形が議論になっている","口之津の小学校か中学校について、統合か、小さいまま残すかが具体的に話し合われていると考えます。",f"2025年度の市の会議では、中学校の統合も検討する時期に来ているという説明がありました。今すぐではないとしながら、行うなら5年から10年かかるという見方も示されています。{c(19)}","子どもの数が見込みほど減らなければ、議論はもっと先になります。")}
<h2 id="fork">分かれ目</h2>
<p>南蛮船が来なくなったときも、石炭が三池港へ移ったときも、町の役目を決めたのは町の外でした。人口が減ること自体は、10年ではおそらく止まりません。けれど、減っていく町に何を残すかは、町の中と、町を出た人の側で決められます。</p>
<p>このサイトは、次の4つが分かれ目だと考えます。</p>
<h3>港を、通る場所から降りる場所にできるか</h3>
<p>フェリーを降りて灯台まで、歩いて約3kmです。その途中に税関の庁舎があります。歩く理由が伝わるだけで、港の意味は変わります。</p>
<h3>本を読み、学べる場所を残せるか</h3>
<p>運営者は2026年8月の文章で、帰省するたびに感じる割り切れなさをこう書きました。</p>
<blockquote cite="https://note.com/jikotaiwa/n/n211b7ea4a20f">集中して本を読んだり勉強したりできるような場所も整っていない。文化的なインフラや新しい選択肢は、この土地から確実に遠のいている。</blockquote>
<p>同じ文章には、反対の面も書かれています。</p>
<blockquote cite="https://note.com/jikotaiwa/n/n211b7ea4a20f">公的なインフラが不足している分を、地縁や個人的な人間関係のセーフティネットが補っている。</blockquote>
<p class="note">井上凱斗<a href="https://note.com/jikotaiwa/n/n211b7ea4a20f">「口之津の実家に帰るたび、私はなぜ絶望するのか」</a>より</p>
<p>人のつながりがあるうちに、誰でも使える場所の形にできるかどうかです。</p>
<h3>覚えている人の話を、残せるか</h3>
<p>積み出しや移住の記録には、資料ごとに数の違うところがあります。家に残る写真や聞いた話は、10年後には集められなくなっているかもしれません。</p>
<h3>出た人が、関わり続けられるか</h3>
<p>帰省の一日でも、資料館に入る、店で食べる、祖父母の話を書きとめることはできます。住んでいなくてもできることを増やせるかどうかです。</p>
<h2 id="voice">あなたの予想と、昔の話を</h2>
<p>予想への反論、記録の間違い、覚えている話があれば、<a href="https://kaitoinoue0921.github.io/contact/">お問い合わせ</a>から送ってください。載せるときは、必ず先に確認します。</p>''')

page("sources.html","出典と注意｜口之津 港のあと、港のこれから","このサイトで使った資料の一覧、試算の計算方法、地図のデータについて。",'''
<h1>出典と注意</h1><p>2026年12月に確認した資料です。開館時間や料金は変わることがあるので、出かける前に公式の案内を確かめてください。</p><ol>'''+"".join(f'<li id="s{i}"><a href="{html.escape(u)}">{t}</a></li>' for i,(t,u) in enumerate(SRC,1))+f'''</ol>
<h2>資料で食い違うところ</h2><p>灯台が点灯した年は1880年（明治13年）とする資料が多く、それに従いました。与論島からの移住者の人数と時期も、資料によって違います。</p>
<h2>人口の試算</h2><p>低いほうは 4,247人 × 31,219 ÷ 38,786（南島原市の2035年と2025年の推計人口、2018年推計）、高いほうは 4,247人 × 5,367 ÷ 6,286（口之津町の2015年と2005年の国勢調査人口）で、どちらも百人単位に丸めています。国の推計には2023年の新しい版があり、町単位の推計は公表資料から見つけられませんでした。</p>
<h2>写真</h2><p>次の写真は、再利用が認められているものをWikimedia Commonsから借り、大きさだけを縮めて載せています。CC BY-SAの写真は、縮小版も同じライセンスで使えます。</p><ul>{"".join(f"<li>{cap(f)}</li>" for f in PH if PH[f][5])}</ul>
<h2>地図</h2><p>背景は<a href="https://maps.gsi.go.jp/development/ichiran.html">地理院タイル</a>、場所の位置と道順は<a href="https://www.openstreetmap.org/copyright">© OpenStreetMap contributors</a>のデータを使っています。距離は地図上の計算で、現地で歩いて確かめたものではありません。</p>''')
