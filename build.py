# 使い方: python3 build.py → index.html などを書き出す
import json,html,re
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
("南島原市「過疎地域持続的発展計画」（令和8年度〜令和12年度）","https://www.city.minamishimabara.lg.jp/kiji00310109/3_10109_80433_up_2ajemcxi.pdf"),
("南島原市「第7期 高齢者福祉計画」概要版、令和6年3月","https://www.city.minamishimabara.lg.jp/kiji00311246/3_11246_63235_up_4whuobag.pdf"),
("長崎新聞「医師が高齢化、相次ぐ閉院」2025年6月16日","https://www.nagasaki-np.co.jp/kijis/?kijiid=6bec7e7c95604bb59d885ec42ce1acf4"),
("長崎新聞「医院の事業承継を決断した医師」2026年1月7日","https://www.nagasaki-np.co.jp/kijis/?kijiid=67c8fcfa257e4fb09c1edad25c5c7c7b"),
("南島原市「チョイソコみなみしまばら」","https://www.city.minamishimabara.lg.jp/kiji0039865/index.html"),
("デジタル庁「モビリティ・ロードマップ2026」","https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/2415ad00-6a79-4ebc-8fb1-51a47b1b0552/11045673/20260721_meeting_mobility_01.pdf"),
("自動運転ラボ「永平寺町のレベル4、当面停止」","https://jidounten-lab.com/u_60140"),
("国土交通省 ドローンによる荷物配送のガイドライン","https://www.mlit.go.jp/seisakutokatsu/freight/content/001601194.pdf"),
("国土交通省「木造戸建の大規模なリフォームと建築確認」","https://www.mlit.go.jp/common/001765901.pdf"),
("セレンディクス「3Dプリンター住宅が珠洲市に完成」","https://www.atpress.ne.jp/news/414347"),
("内閣府 ムーンショット目標6（量子コンピュータ）の評価資料、2025年4月17日","https://www8.cao.go.jp/cstp/gaiyo/yusikisha/20250417/siryo2.pdf"),
("内閣官房 耐量子計算機暗号への移行に関する会議資料","https://www.cas.go.jp/jp/seisaku/pqc/dai2/shiryo1.pdf"),
("生活ガイド.com 南島原市の空き家（2023年 住宅・土地統計調査と市の制度）","https://www.seikatsu-guide.com/keyword/1400/42/42214/"),
("土地代データ 口之津町の基準地価（2026年）","https://tochidai.info/area/kuchinotsucho/"),
("ハトマークサイト 南島原市の売一戸建て（2026年12月25日に閲覧）","https://www.hatomarksite.com/search/zentaku/buy/house/area/42/list?m_adr%5B%5D=42214"),
("全国商工新聞「南島原市の補助金74万円で空き家解体に活路」2024年7月1日","https://www.zenshoren.or.jp/2024/07/01/post-32604"),
("解体無料見積ガイド 南島原市の老朽危険空家除却支援事業","https://www.kaitai-guide.net/hojokin/areahj/nagasaki/minamishimabarashi/"),
("国土交通省 空家法改正の概要","https://www.kkr.mlit.go.jp/kensei/jutaku/ol9a8v0000035gqj-att/2.pdf"),
("法務省「相続登記の申請義務化について」","https://www.moj.go.jp/MINJI/minji05_00599.html"),
("法務省 相続土地国庫帰属制度で引き取れない土地","https://www.moj.go.jp/MINJI/minji05_00461.html"),
("国税庁 No.3306 被相続人の居住用財産（空き家）を売ったときの特例","https://www.nta.go.jp/taxes/shiraberu/taxanswer/joto/3306.htm"),
("南島原市「老朽危険空家除却費支援事業」（2026年11月16日更新、受付終了）","https://www.city.minamishimabara.lg.jp/kiji00312867/index.html"),
("南島原市「移住に伴う空き家の改修費の一部を補助」（2022年12月13日更新）","https://www.city.minamishimabara.lg.jp/kiji0037334/index.html"),
("南島原市「水道事業経営戦略（改定版）2025-2034」概要版","https://www.city.minamishimabara.lg.jp/kiji00312464/3_12464_80278_up_rznu3ops.pdf"),
("アットホーム「一戸建ての修繕費は平均いくら？」","https://www.athome.co.jp/contents/data/trend/house-repairs/"),
("ハトマークサイト 南島原市の貸家（2026年12月25日に閲覧）","https://www.hatomarksite.com/search/zentaku/rent/home/area/42/list?m_adr%5B%5D=42214"),
("国土交通省 空き家等の売買にかかる仲介手数料の見直し","https://www.mlit.go.jp/tochi_fudousan_kensetsugyo/const/content/001749923.pdf"),
("南島原市「固定資産税額を算出します。」（2008年8月1日更新）","https://www.city.minamishimabara.lg.jp/kiji003581/index.html"),
("南島原市「口之津図書館」（2021年6月9日更新）","https://www.city.minamishimabara.lg.jp/kiji0034164/index.html"),
("JS日本の学校「口加高等学校」（民間の学校情報。生徒数は2026年4月、進路は2026年3月の卒業生）","https://school.js88.com/scl_h/22047240?page=8"),
]
# 本文で使わなくなった資料。番号は残りを詰めて振り直す（c() には SRC の元の番号を書く）
DROP={34,35,37,38,39}
num=lambda i:i-sum(k<i for k in DROP)
def c(*n):
    assert not DROP&set(n),n
    return "".join(f'<sup><a href="sources.html#s{num(i)}" aria-label="出典{num(i)}">[{num(i)}]</a></sup>' for i in n)
URL="https://kaitoinoue0921.github.io/kuchinotsu/"
# 各ページの最後に置く案内（いまのページ: 次のページ、見出し、中身）
NEXT={"index.html":("history.html","港の歴史","南蛮船と石炭で二度栄えた港の記録"),
"history.html":("policy.html","市の政策","合併から20年の目標と、その結果"),
"policy.html":("future.html","10年後","2036年ごろの人口の試算と、橋や学校の計画"),
"future.html":("life.html","暮らしと家","通院、移動、水道、家と土地の値段"),
"life.html":("sources.html","出典と注意","使った資料の一覧と、計算の方法"),
"sources.html":("index.html","いまの口之津","町の数字と地図に戻る")}
def three(label,items):
    return f'<section class="three" aria-label="{label}">'+"".join(f'<p><span>{a}</span><strong>{b}</strong><em>{d}</em></p>' for a,b,d in items)+'</section>'
NAV=[("index.html","いま"),("history.html","港の歴史"),("policy.html","市の政策"),("future.html","10年後"),("life.html","暮らしと家"),("sources.html","出典")]
def page(f,title,desc,body,head="",main=True):
    nav="".join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in NAV)
    if f in NEXT:
        u,t,d=NEXT[f]; nx=f'<a class="next" href="{u}"><span>次のページ</span><b>{t}</b><small>{d}</small></a>'
    else: nx=""
    # 文章のページは、見出しと最初の図を全幅に、その下を目次と本文の2列にする
    m=re.search(r'<nav class="toc".*?</nav>',body,re.S)
    if m: body=f'<div class="head">{body[:m.start()]}</div><div class="cols">{m.group()}<div class="body">{body[m.end():]}{nx}</div></div>'
    b=f"<main>{body if m else body+nx}</main>" if main else body+f'<div class="nextbox">{nx}</div>'
    open(f,"w").write(f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}{'' if f=='index.html' else f}"><meta property="og:image" content="{URL}photos/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{URL}{'' if f=='index.html' else f}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><circle cx='16' cy='16' r='15' fill='%231f5f73'/><path d='M5 19q5.500-6 11 0t11 0' stroke='white' stroke-width='3' fill='none'/></svg>">
{head}<link rel="stylesheet" href="style.css"></head><body>
<header><a class="logo" href="index.html">口之津 港のあと、港のこれから</a><nav aria-label="ページ">{nav}</nav></header>
{b}
<footer>最終更新 2026年12月26日。運営 井上凱斗。町や市の公式サイトではありません。誤りのご指摘や昔の話は<a href="https://kaitoinoue0921.github.io/contact/">お問い合わせ</a>へ。</footer>
</body></html>''')

# ---------- 写真 ----------
# ファイル名: (代替文, 説明, 撮影者, ライセンス, ライセンスURL, 元のページ)。自分で撮った写真は最後の3つを空にする
PH={
'ferry.webp':('白と青の船体の島鉄フェリー', '口之津港の島鉄フェリー（2007年）', 'Shacho0822', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Shimatetsu_Ferry.JPG'),
'statue.webp':('青空を背にした神父の胸像', '2012年10月撮影', 'shikabane taro', 'CC BY 3.0', 'https://creativecommons.org/licenses/by/3.0/', 'https://commons.wikimedia.org/wiki/File:%E3%82%A2%E3%83%AC%E3%83%83%E3%82%B5%E3%83%B3%E3%83%89%E3%83%AD%E3%83%BB%E3%83%B4%E3%82%A1%E3%83%AA%E3%83%8B%E3%83%A3%E3%83%BC%E3%83%8E,_Alessandro_Valignano_-_panoramio.jpg'),
'customs.webp':('白い板張りに瓦屋根の旧税関庁舎', '2012年10月撮影', 'shikabane taro', 'CC BY 3.0', 'https://creativecommons.org/licenses/by/3.0/', 'https://commons.wikimedia.org/wiki/File:%E5%8F%A3%E4%B9%8B%E6%B4%A5%E6%AD%B4%E5%8F%B2%E6%B0%91%E4%BF%97%E8%B3%87%E6%96%99%E9%A4%A8_-_panoramio.jpg'),
'shirahama.webp':('弧を描く砂浜と松林', '南から見た浜（2021年10月）', 'Hotaru2022', 'CC BY-SA 4.0', 'https://creativecommons.org/licenses/by-sa/4.0/', 'https://commons.wikimedia.org/wiki/File:Shiramaha_Beach_in_Minamishimabara_from_south.jpg'),
'port-1912.webp':('船が何隻も停泊する口之津の湾を高台から見た白黒写真', '明治期の口之津港の全景。1912年1月刊『日本写真帖』から。国立国会図書館所蔵', '田山宗尭 編', '著作権保護期間満了', 'https://dl.ndl.go.jp/pid/762376', 'https://commons.wikimedia.org/wiki/File:NDL-DC_762376_0108_0021crd-KuchinotsuZenkei.jpg'),
'old-terminal.webp':('島鉄フェリーと書かれた2階建ての建物', '建て替わる前のフェリーターミナル（2007年）', 'Shacho0822', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Kuchinotsu_port.JPG'),
'station.webp':('南蛮船来航の地 口之津駅と書かれた駅舎', '廃止前の口之津駅（2008年1月公開の写真）', 'Rsa', 'CC BY-SA 3.0', 'https://creativecommons.org/licenses/by-sa/3.0/', 'https://commons.wikimedia.org/wiki/File:Kuchinotsu_Station.JPG'),
'school.webp':('草の茂る敷地に残る石の門柱と記念碑', '2005年に閉校した口之津第一小学校の跡（2024年12月）', 'Ackeyyama', 'CC0', 'https://creativecommons.org/publicdomain/zero/1.0/deed.ja', 'https://commons.wikimedia.org/wiki/File:Site_of_Kuchinotsu_Town_Daiichi_Elementary_School.jpg'),
}
def cap(f):
    a,d,w,l,lu,pg=PH[f]
    return f'{d}。撮影 {w}' if not pg else f'{d}。<a href="{pg}">{w}</a>、<a href="{lu}">{l}</a>'
from PIL import Image
def fig(f,k="",lazy=True):
    w,h=Image.open("photos/"+f).size
    return f'<figure class="ph {k}"><img src="photos/{f}" alt="{PH[f][0]}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""}><figcaption>{cap(f)}</figcaption></figure>'

# ---------- 場所 ----------
# photo: photos/ に置いたファイル名を書くと表示される
S=[
dict(id="terminal",photo="ferry.webp",n="口之津港ターミナルビル",k="いまの港の入口",p=[32.6093,130.18582],t=["天草の鬼池港とを約30分で結ぶフェリーが発着します。2020年3月20日に開いた建物で、中に口之津歴史民俗資料館の本館、市役所の支所、売店、観光情報コーナーが入っています。","歩き始める前に本館を見ておくと、このあとの場所がつながって見えます。"],d=[("資料館","9:00〜17:00（入館16:30まで）"),("休み","月曜、12月29日〜1月3日"),("料金","一般200円、高校生150円、小中学生100円。分館と共通")],s=[8,4]),
dict(id="statue",photo="statue.webp",n="ヴァリニャーノ神父像",k="1579年に来た巡察師",p=[32.61,130.18594],t=["イエズス会の巡察師ヴァリニャーノは1579年に口之津へ上陸し、日本各地の宣教師を集める会議の場所にこの港を選びました。","当時の口之津は、布教の方針が話し合われる町でした。"],d=[],s=[2]),
dict(id="nanban",n="南蛮船来航の地",k="いまは公園の中にある港の跡",p=[32.61257,130.18204],t=["開田公園の中に記念碑が立つ、長崎県の指定史跡です。1567年にポルトガル船3隻が入港し、1576年から1582年にかけても2隻ずつ4度来航したと伝わります。","碑が海から離れているのは、長い年月の埋め立てと開発で岸が動いたためです。一帯には唐人町という字名が残っています。"],d=[("行き方","ターミナルから約600m")],s=[3,2,20]),
dict(id="customs",photo="customs.webp",n="旧長崎税関口之津支署",k="石炭の時代の税関",p=[32.60517,130.19578],t=["石炭の輸出が急増し、税関の仕事が追いつかなくなった1899年に新築された庁舎です。木造瓦葺き平屋の洋風建築で、1980年に国から払い下げを受け、いまは資料館の分館です。","敷地の与論館では、与論島から移り住んだ人々の長屋が縮小再現されています。"],d=[("見学","本館と共通の券。9:00〜17:00（入館16:30まで）"),("休み","月曜、12月29日〜1月3日")],s=[1,4]),
dict(id="light",n="口之津灯台",k="1880年に点灯",p=[32.60174,130.19734],t=["石炭船の出入りが増えた1880年に点灯した灯台です。白く塗られていますが、中身は八角形のレンガ造りです。設計者は分かっていません。","初代のレンズは資料館に残されています。"],d=[("注意","周辺の道は狭い農道です")],s=[5,6]),
dict(id="yoron",n="与論島民住居の跡",k="積み出しを担った人々の住まい",p=[32.60958,130.19614],t=["1898年の台風と干ばつ、疫病で飢饉になった与論島から、翌年、口之津へ集団移住が始まりました。石炭を船に積む仕事に就き、慣れない言葉と重い労働のなかで長屋に暮らしたと伝わります。"],d=[],s=[7,4]),
dict(id="shirahama",photo="shirahama.webp",n="白浜海水浴場",k="白砂と松林",p=[32.60771,130.17521],t=["有明海と橘湾の境にある砂浜で、松林の中がキャンプ場になっています。2026年の海開きは7月18日から8月30日まででした。"],d=[],s=[12]),
dict(id="ako",n="あこう群落",k="海流が運んだ南の木",p=[32.59344,130.17608],t=["南方系の木、あこうが20本ほど群生し、高さ20mに達するものもあります。種が海流に運ばれて根付いたもののほか、防風や防潮のために植えられたものもあるとされています。"],d=[],s=[9]),
dict(id="sezume",n="瀬詰崎",k="島原半島の南の端",p=[32.59145,130.16864],t=["天草との間の早崎瀬戸を見下ろす岬で、灯台と展望台があります。潮の流れが速く、春の大潮のころには渦が見られることがあります。","足元の黒い岩は約430万年前の早崎玄武岩で、島原半島で最も古い岩石の一つです。"],d=[("注意","駐車スペースはありますが、道幅が狭い所です")],s=[11,10]),
]
for p in S:
    if p.get("photo"): p["alt"],p["cap"]=PH[p["photo"]][0],cap(p["photo"])
json.dump(S,open("spots.json","w"),ensure_ascii=False)
R=json.load(open("routes.json"))
YOUNG=[("15〜29歳の割合","市全体","19.1%（1980年）から8.2%（2020年）に減った。市は、進学や就職による市外への流出が理由だとしている",(28,)),
("転入と転出","市全体","毎年、転出が転入を上回り、差は年300人前後",(28,)),
("高校","口之津町","口加高校の生徒は201人（2026年4月。民間サイトの集計）",(57,)),
("仕事","市全体","働く人の22.5%が農業などの第一次産業（2020年）。長崎県の平均は6.7%",(28,)),
("学ぶ場所","口之津町","図書館が1館、蔵書101,500冊。開館は10時から18時、金曜は12時から20時（2021年6月更新の案内）。学習席の数は案内に載っていない",(56,)),
("地元に残りたいか","市全体","地元の学生に尋ねる調査を、市は行っていない（2026年8月の会議での回答）",(27,))]
FACTS=[("人口","口之津町","4,247人、2,301世帯（2026年3月末）。1990年は7,866人",(14,13)),
("65歳以上","口之津町","4割を超える（2015年）。市内8町で最も高い",(13,)),
("医療","口之津町","2025年10月、開業35年の医院を40歳の医師が引き継いだ",(31,)),
("医師","市全体","約50人、平均65.5歳（2025年6月の記事）",(30,)),
("交通","口之津町","鉄道は2008年に廃止。路線バス、予約制の乗り合い、天草へのフェリーがある",(13,28,32,8)),
("小学校","口之津町","2005年に3校が1校になった",(25,)),
("空き家","市全体","住宅の18.51%（2023年）",(40,)),
("住宅地の地価","口之津町","2地点で1平方メートル13,000円と8,000円（2026年）。1年で2.26%と1.96%の下落",(41,))]
rows=lambda F:'<table class="now"><tbody>'+"".join(f'<tr><th>{a}<small>{b}</small></th><td>{t}{c(*n)}</td></tr>' for a,b,t,n in F)+'</tbody></table>'
# 時刻表の形の年表。人口の行だけ大きくし、棒の長さを人数に比例させる
BOARD=[("1567","ポルトガル船が3隻入港",0,3),("1878","三池炭の積出港に指定される",0,1),("1906","石炭の輸出が月10万トンで最高に",0,1),("1908","大牟田に三池港が開く",0,1),
("1990","町の人口",7866,13),("2005","3つの小学校が1つになる",0,25),("2008","口之津を通る鉄道が廃止",0,13),("2015","町の人口",5367,13),("2020","新しい港のビルが開館",0,8),("2026","町の人口",4247,14)]
board='<ol class="tt">'+"".join(f'<li><b>{a}</b><span>{b}{c(n)}</span></li>' for a,b,v,n in BOARD if not v)+'</ol>'
GO=[("大学と短大",36),("専修・各種学校",30),("就職とその他",8),("浪人・予備校",3)]
go='<ul class="go">'+"".join(f'<li><span>{a}</span><strong>{n}<small>人</small></strong><span class="ppl" aria-hidden="true">{"<b></b>"*n}</span></li>' for a,n in GO)+'<li class="none"><span>市内に残った人</span><strong>資料なし</strong></li></ul>'
# 最初の画面に添える小さな図。2015年までは国勢調査、2026年は市の集計なので、間は薄くして点線にする
PD=[(1990,7866),(1995,7095),(2000,6872),(2005,6286),(2010,5791),(2015,5367)]
sx=lambda y:(y-1990)/36*100
sy=lambda v:100-v/8800*100
_l=" ".join(f"{sx(y):.2f},{sy(v):.2f}" for y,v in PD)
sea=f'''<figure class="sea"><h2>町の人口</h2><div role="img" aria-label="1990年7,866人、2015年5,367人、2026年4,247人"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polygon points="0,100 {_l} {sx(2015):.2f},100" fill="#1f5f73"/><polygon points="{sx(2015):.2f},100 {sx(2015):.2f},{sy(5367):.2f} 100,{sy(4247):.2f} 100,100" fill="#1f5f73" opacity=".45"/><path d="M{sx(2015):.2f} {sy(5367):.2f}L100 {sy(4247):.2f}" stroke="#1f5f73" stroke-width="2" stroke-dasharray="4 4" vector-effect="non-scaling-stroke" fill="none"/></svg></div>
<p class="yr"><span>1990年<b>7,866人</b></span><span>2015年<b>5,367人</b></span><span>2026年<b>4,247人</b></span></p>
<figcaption>2015年までは国勢調査、{c(13)}2026年は3月末の市の集計です。{c(14)}</figcaption></figure>'''
# 他のページの中身を、具体的な事実で見せる（リンク先、見出し、事実、写真か数字、リンクの文字）
TOPIC=[
("history.html","石炭の輸出で、月10万トンを記録した港でした",f"1906年の記録です。{c(1)}2年後に大牟田で三池港が開きました。{c(1)}",fig('port-1912.webp'),"港の歴史を読む"),
("policy.html","2005年に、3つの小学校が1つになりました",f"翌年の合併で南島原市になりました。{c(25)}市の人口の目標と、その結果も載せています。",fig('school.webp'),"市の政策と結果を読む"),
("future.html","天草への橋は、事業化に至っていません",f"いまはフェリーが鬼池港との間を約30分で結んでいます。{c(16,8)}",fig('ferry.webp'),"10年後の推計と計画を読む"),
("life.html","市の住宅の18.51%が空き家です",f"2023年、南島原市全体の割合です。{c(40)}土地の値段や、家を壊す費用も載せています。",'<div class="homes" role="img" aria-label="住宅100軒のうち、およそ19軒が空き家">'+"".join(f'<i{" class=e" if k<19 else ""}></i>' for k in range(100))+'</div><p class="hcap">住宅を100軒とすると、色のない約19軒が空き家</p>',"暮らしと家の資料を読む"),
]
topics="".join(f'<li><div>{v}</div><h3>{h}</h3><p>{t}</p><a href="{u}">{l}</a></li>' for u,h,t,v,l in TOPIC)
page("index.html","口之津 港のあと、港のこれから｜長崎の港町の現状を知るサイト","長崎県南島原市口之津町の現状を、若い人の転出、高校、仕事、医療、交通、空き家の数字と地図で示します。港の歴史、市の政策、将来の推計も出典付きで載せています。",'''
<div class="top"><section class="hero">
<div class="intro"><h1>口之津</h1><p class="what">長崎の小さな港町の現状を、<br>数字と資料で知るサイト</p>
<p>口之津は島原半島の南の端にある町です。若い人の進路、医療、交通、学校、家がいまどうなっているかを、市や国の資料から出典付きでまとめています。</p>
<p class="go2"><a class="btn" href="#now">いまの数字を見る</a><a href="#app">地図で場所を見る</a></p></div>
%s</section>
<section class="three" aria-label="主な数字"><p><span>15〜29歳の割合</span><strong>19.1<small>%%</small> → 8.2<small>%%</small></strong><em>南島原市、1980年と2020年%s</em></p>
<p><span>高校を出て進学した人</span><strong>77<small>人のうち</small> 66<small>人</small></strong><em>口加高校、2026年3月、民間サイトの集計%s</em></p>
<p><span>医師の平均年齢</span><strong>65.5<small>歳</small></strong><em>南島原市、2025年%s</em></p></section></div>
<section class="sec"><h2>このサイトでわかること</h2><ul class="topics">%s</ul></section>
<section class="sec" id="now"><h2>いまの口之津</h2><p>町だけの数字がないものは、市全体の数字を載せています。</p>
<div class="two"><div><h3>若い人をめぐる数字</h3>%s</div><div><h3>町の暮らし</h3>%s</div></div></section>
<section class="sec"><h2>高校を出た77人の行き先</h2><p>口之津町にある口加高校の、2026年3月の卒業生です。民間の学校情報サイトの集計で、%s学校や県の資料ではまだ確かめられていません。印1つが1人です。</p>%s</section>
<section class="sec"><h2>町のできごと</h2>%s</section>
<div class="app" id="app"><div id="map" role="region" aria-label="口之津の地図"></div>
<div class="side" id="side"><div id="home">
<h2>場所と歴史の跡</h2>
<div class="modes" role="group" aria-label="歩くコース"><button data-r="port" aria-pressed="false">港をめぐる %s</button><button data-r="cape" aria-pressed="false">岬まで行く %s</button></div>
<p class="note" id="rnote" aria-live="polite">コースを選ぶと、道順が地図に出ます。</p>
<ol class="list" id="list"></ol>
</div><div id="detail" class="detail" hidden></div></div></div>
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>const S=%s,R=%s;</script><script src="map.js"></script>'''%(sea,c(28),c(57),c(30),topics,rows(YOUNG),rows(FACTS),c(57),go,board,R["port_label"],R["cape_label"],json.dumps([{**s,"src":[[num(i),SRC[i-1][0],SRC[i-1][1]] for i in s["s"]]} for s in S],ensure_ascii=False),json.dumps(R,ensure_ascii=False)),
'<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">\n',main=False)

# ---------- 歴史 ----------
relay='''<figure class="relay"><div><h3>1878年から</h3><ol><li>大牟田</li><li class="way">小型船で約70km</li><li class="on">口之津</li><li class="way">大型船に積み替え</li><li>海外</li></ol></div>
<div><h3>1908年から</h3><ol><li>三池港</li><li class="way long">大型船が港に入り、直接積む</li><li>海外</li></ol></div>
<figcaption>石炭の運び方。三池港ができると、口之津での積み替えが要らなくなりました。</figcaption></figure>'''
page("history.html","口之津の歴史｜南蛮船と石炭、二度栄えた港","長崎県口之津の港の歴史。1562年の開港、南蛮船、1878年からの三池炭の積み出し、与論島からの移住、三池港の開港後まで。",f'''
<h1>二度栄えた港</h1>
<p class="lead">1562年の開港から、石炭の積み出し、2020年の新しいターミナルビルまでの記録です。</p>
{fig('port-1912.webp','wide',False)}
<nav class="toc" aria-label="目次"><a href="#nanban">南蛮船の港（1562〜1582）</a><a href="#coal">石炭の港（1878〜1908）</a><a href="#yoron">与論島から来た人々（1899〜）</a><a href="#after">船が去ったあと</a></nav>
<h2 id="nanban">南蛮船の港</h2>
<p>1562年、領主の有馬義貞がこの港を貿易のために開きました。翌年には宣教師アルメイダが教会を建て、1564年には布教の責任者トーレスが口之津を拠点に選びます。{c(2,20)}</p>
<p>1567年にポルトガル船3隻が入り、1576年、79年、80年、82年にも2隻ずつ来たと伝わります。{c(3)}長崎にポルトガル船が入るのは口之津より4年あとのことです。{c(1)}最初の来航を1562年とする資料もあり、年は一つに定まっていません。{c(2)}</p>
<p>1579年には巡察師ヴァリニャーノが上陸し、各地の宣教師を集めた会議を開きました。{c(2)}しかし1637年の島原・天草一揆のあと、幕府が鎖国の体制を固めると、港は表舞台から遠ざかります。{c(1)}</p>
<h2 id="coal">石炭の港</h2>
<p>約240年後の1878年、口之津は三池炭鉱の石炭の積出港に指定されました。炭鉱のある大牟田の海は遠浅で、一日に二度干潟になるため、大型船が入れなかったからです。{c(1)}</p>
{relay}
<p>1896年には開港の指定を受け、1899年に税関の新しい庁舎が建ちます。1906年には月10万トンという最高の輸出量を記録しました。{c(1)}</p>
<p>その同じ時期に、大牟田では三池港の工事が進んでいました。積み替えの費用がかさみ、大型船に直接積める港が必要とされたのです。1908年に三池港が開くと、口之津の貿易は衰えていきました。{c(1)}</p>
<h2 id="yoron">与論島から来た人々</h2>
<p>にぎわいを支えたのは、石炭を船に積む人々でした。1898年、与論島は台風と干ばつと疫病で飢饉になります。人手を求める炭鉱の側と島の村長が話をまとめ、最初の募集に240人が応じました。{c(7)}集団移住は1899年に始まったとされます。{c(4)}</p>
<p>船で約9日かけて着いた人々は長屋に入り、言葉も習慣も違う土地で重い労働に就きました。1901年には村長自身も400人を率いて移り住んだと伝わります。{c(7)}総数は資料によって違うため、ここでは一つの数字に決めていません。</p>
<h2 id="after">船が去ったあと</h2>
<p>貿易の港ではなくなっても、税関の庁舎と灯台は残りました。庁舎は1980年に国から払い下げを受け、資料館として使われています。{c(4)}2008年には島原鉄道の口之津を通る区間が廃止され、{c(13)}2020年には新しいターミナルビルが開きました。{c(8)}</p>
{fig('station.webp')}
{fig('old-terminal.webp','mid')}
<p>合併後の目標と結果は、<a href="policy.html">市の政策</a>にまとめています。</p>''')

# ---------- 政策 ----------
# 指標、目標、実績、達成率（目標と実績から計算した値）。棒は200%で切る
ROWS=[("移住者","60人","98人","163%"),("外国人観光客（宿泊）","700人","4,173人","596%"),("そうめん出荷額","64億円","65億円","102%"),("民泊の利用者","3,000人","2,447人","82%"),("観光客","126万人","82万9千人","66%"),("生まれた子ども","280人","163人","58%"),("サテライトオフィスの誘致（累計）","3件","0件","0%")]
pct=lambda e:int(e[:-1])
bars='<figure><ul class="kpi">'+"".join(f'<li><b>{a}</b><span class="gr">目標 {b}、実績 {d}</span><span class="bar" aria-hidden="true"><i class="{"ok" if pct(e)>=100 else ""}{" over" if pct(e)>200 else ""}" style="width:{min(pct(e),200)/2}%"></i></span><strong>{e}</strong></li>' for a,b,d,e in ROWS)+'</ul><figcaption>2025年度の実績を、目標に対する割合で表した図。縦の線が目標（100%）です。596%の棒は200%で切っています。生まれた子どもの割合は、市の表では59%ですが、目標と実績から計算すると58%です。</figcaption></figure>'
page("policy.html","南島原市の政策をふりかえる｜目標と結果","2006年の合併から20年、南島原市が立てた目標と実際の結果を、人口、学校、自転車道などについて市の資料で並べます。",f'''
<h1>市は何を目指し、どうなったか</h1>
<p class="lead">口之津町は2006年3月31日、周りの7つの町と合併して南島原市になりました。それから20年の目標と結果を、市の資料から並べます。</p>
{three("要点",[("人口","44,000<small>人</small> → 37,506<small>人</small>",f"2037年の目標と、2026年1月の推計{c(13,26)}"),("移住者","60<small>人</small> → 98<small>人</small>",f"2025年度の目標と実績{c(21)}"),("生まれた子ども","280<small>人</small> → 163<small>人</small>",f"2025年度の目標と実績{c(21)}")])}
<nav class="toc" aria-label="目次"><a href="#pop">人口の目標</a><a href="#score">2025年度の成績</a><a href="#school">小学校の統合</a><a href="#road">線路跡の自転車道</a></nav>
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
{bars}
<p>移住者は3年続けて目標を超えました。一方、移住の98人に対して、生まれた子どもは163人で、目標の6割ほどです。</p>
<p>2026年8月の検討会議では、地元の学生に市内に残りたいかを尋ねる調査をしているかという質問に、市は、行っておらず状況を把握できていないと答えています。{c(27)}</p>
<h2 id="school">小学校の統合</h2>
<p>口之津では合併前の2005年3月に、3つの小学校が1つになりました。{c(25)}市全体でも統合が進み、合併した2006年度と比べて本校が12校、分校が4校減っています。2025年度の時点で残るのは本校13校、分校2校です。{c(19)}口之津小学校の児童は、2012年度には237人でした。{c(25)}</p>
{fig('school.webp')}
<h2 id="road">線路跡の自転車道</h2>
<p>2008年に廃止された鉄道の跡を、市内32.1kmの自転車道にする事業です。初めは約35億円で、2023年度に全線が開く計画でした。{c(24,18)}</p>
<p>工事の遅れなどで予定は2度延び、いまは2027年度の全線開通を目指しています。事業費は70億円まで膨らむ見通しで、そのうち市の負担は約12億円です。2026年11月の時点で、断続的に26kmが使えます。{c(18)}</p>
<p>この先の推計と計画は、<a href="future.html">10年後の口之津</a>にあります。</p>''')

# ---------- 10年後 ----------
D=[(1990,7866),(1995,7095),(2000,6872),(2005,6286),(2010,5791),(2015,5367)]
NOW=4247; LO=round(NOW*31219/38786,-2); HI=round(NOW*5367/6286,-2)
# 広い画面用と狭い画面用の2枚を書き出し、文字の大きさを保つ
def chart_svg(W,k,years):
    X=lambda y:50+(y-1990)*(W-90)/46
    Y=lambda v:240-v*200/8000
    pts=" ".join(f"{X(y):.0f},{Y(v):.0f}" for y,v in D)
    g="".join(f'<line x1="50" x2="{W-40}" y1="{Y(v)}" y2="{Y(v)}" stroke="#d9dfe1"/><text x="42" y="{Y(v)+5}" text-anchor="end">{v:,}</text>' for v in(0,2000,4000,6000,8000))
    g+="".join(f'<text x="{X(y):.0f}" y="262" text-anchor="middle">{y}</text>' for y in years)
    return f'''<svg class="{k}" viewBox="-8 0 {W+8} 275" role="img" aria-label="口之津町の人口。1990年7,866人から2015年5,367人、2026年4,247人。2036年は約{LO:,.0f}〜{HI:,.0f}人と試算。"><g font-family="sans-serif" font-size="14" fill="#5c676c">{g}</g>
<polyline points="{pts}" fill="none" stroke="#1f5f73" stroke-width="3"/>{"".join(f'<circle cx="{X(y):.0f}" cy="{Y(v):.0f}" r="4" fill="#1f5f73"/>' for y,v in D)}
<path d="M{X(2026):.0f} {Y(NOW):.0f}L{X(2036):.0f} {Y(HI):.0f}V{Y(LO):.0f}Z" fill="#a8452f" opacity=".35"/><circle cx="{X(2026):.0f}" cy="{Y(NOW):.0f}" r="5" fill="#fff" stroke="#1f5f73" stroke-width="3"/>
<g font-family="sans-serif" font-size="15" fill="#22282b"><text x="{X(1990)+8:.0f}" y="{Y(7866)-8:.0f}">7,866</text><text x="{X(2015):.0f}" y="{Y(5367)-12:.0f}" text-anchor="middle">5,367</text><text x="{X(2026):.0f}" y="{Y(NOW)-14:.0f}" text-anchor="middle">4,247</text><text x="{W-40}" y="{Y(LO)+24:.0f}" text-anchor="end" fill="#a8452f">試算 {LO:,.0f}〜{HI:,.0f}</text></g></svg>'''
chart=f'''<figure>{chart_svg(660,"w",(1990,2000,2015,2026,2036))}{chart_svg(345,"n",(1990,2000,2015,2026,2036))}
<figcaption>口之津町の人口。青い線は国勢調査、{c(13)}白丸は2026年3月末の市の集計、{c(14)}赤はこのサイトの試算です。調査の種類が違うため、線と白丸はつないでいません。</figcaption></figure>'''
page("future.html","10年後の口之津｜推計と計画","2036年ごろの口之津に関わる、人口の試算、橋、自転車道、学校についての推計と計画を出典付きで並べます。",f'''
<h1>10年後の口之津</h1>
<p class="lead">2036年ごろの口之津に関わる推計と計画を、資料から並べます。</p>
{three("要点",[("町の人口","4,247<small>人</small> → "+f"{LO:,.0f}〜{HI:,.0f}<small>人</small>",f"2026年3月末{c(14)}と、2036年の試算（このサイトの計算）"),("天草への橋","事業化に至らず",f"いまはフェリーが約30分で結ぶ{c(16,8)}"),("線路跡の自転車道","2027<small>年度</small>",f"全線開通の目標。26kmは使える{c(18)}")])}
<nav class="toc" aria-label="目次"><a href="#now">いま分かっていること</a><a href="#calc">2036年の人口の試算</a><a href="#bridge">天草への橋</a><a href="#cycle">線路跡の自転車道</a><a href="#school">小中学校</a><a href="#voice">間違いの指摘と、昔の話</a></nav>
<h2 id="now">いま分かっていること</h2>
<p>口之津町の人口は1990年の7,866人から、2015年には5,367人になりました。{c(13)}2026年3月末の市の集計では4,247人、2,301世帯です。{c(14)}1世帯あたり1.8人ほどになります。2015年の時点で65歳以上が4割を超え、市内の8つの町で最も高い割合でした。{c(13)}</p>
{chart}
<h2 id="calc">2036年の人口の試算</h2>
<p>口之津町だけの推計は、公表資料から見つけられませんでした。いまの4,247人に二通りの減り方を当てはめると、2036年は{LO:,.0f}〜{HI:,.0f}人になります。低いほうは南島原市全体の2025年から2035年の推計の減り方、{c(15)}高いほうは口之津町の2005年から2015年の減り方{c(13)}です。計算式は<a href="sources.html">出典と注意</a>にあります。</p>
<h2 id="bridge">天草への橋</h2>
<p>口之津と天草を結ぶ橋の構想は、事業化に至っていません。{c(16)}2026年10月には、地元の団体が調査の再開を国に求めました。{c(17)}いまはフェリーが鬼池港との間を約30分で結んでいます。{c(8)}</p>
<h2 id="cycle">線路跡の自転車道</h2>
<p>市は2027年度の全線開通を目指しています。予定はこれまでに2度延びました。{c(18)}経緯と事業費は<a href="policy.html#road">市の政策</a>にあります。</p>
<h2 id="school">小中学校</h2>
<p>2025年度の市の会議では、中学校の統合も検討する時期に来ているという説明がありました。今すぐではないとしながら、行うなら5年から10年かかるという見方も示されています。{c(19)}</p>
<p>買い物、通院、水道、家については、<a href="life.html">暮らしと家</a>にまとめています。</p>
<h2 id="voice">間違いの指摘と、昔の話</h2>
<p>記録の間違いや、覚えている話があれば、<a href="https://kaitoinoue0921.github.io/contact/">お問い合わせ</a>から送ってください。載せるときは、必ず先に確認します。</p>
<p class="note">このページには2026年12月25日の公開時、運営者の予想と意見を載せていました。資料で示せる内容に絞るため、のちに外しました。</p>''')

# ---------- 暮らしと家 ----------
# 仮の家（木造100㎡・築45年・土地200㎡）の10年間。単位は万円、支出はマイナス
LAND=13000*200/10000; TAX10=20; FIX10=200; KEEP10=50; START=100; FEE=33; CLEAR=30; RENT10=4.5*120; DLO,DHI=185,360
OPT=[("住み続ける",-(TAX10+FIX10),-(TAX10+FIX10)),
("貸す",RENT10*.5-(START+FIX10+TAX10),RENT10-(START+FIX10+TAX10)),
("家のまま売る",30-FEE-CLEAR,300-FEE-CLEAR),
("壊して土地を売る",LAND-FEE-CLEAR-DHI,LAND-FEE-CLEAR-DLO),
("空き家で持ち、10年後に壊して売る",0,0)]
def land(p,r,n=10): return p*200, round(p*200*(1-r/100)**n,-4)
L1,L2=land(13000,2.26),land(8000,1.96)
_e=L1[1]/10000-FEE-CLEAR-TAX10-KEEP10; OPT[4]=(OPT[4][0],_e-DHI,_e-DLO)
sg=lambda v:("＋" if v>0 else "−" if v<0 else "")+f"{abs(v):,.0f}"
def span(a,b): return sg(a)+"万円" if a==b else f"{sg(a)}万〜{sg(b)}万円"
PX=lambda v:200+v*180/400
opt="".join(f'<text x="0" y="{24+i*46}">{n}</text><text x="400" y="{24+i*46}" text-anchor="end">{span(a,b)}</text><rect x="{PX(a)-(3 if a==b else 0):.0f}" y="{31+i*46}" width="{max(6,PX(b)-PX(a)):.0f}" height="9" rx="2" fill="{"#a8452f" if b<=0 else "#1f5f73"}"/>' for i,(n,a,b) in enumerate(OPT))
optfig=f'''<figure class="opt"><svg viewBox="0 0 400 262" role="img" aria-label="仮の家の10年間の収支。{"、".join(n+" "+span(a,b) for n,a,b in OPT)}"><line x1="200" x2="200" y1="6" y2="238" stroke="#5c676c" stroke-dasharray="3 3"/><g font-family="sans-serif" font-size="14" fill="#22282b">{opt}</g><text x="200" y="256" text-anchor="middle" font-family="sans-serif" font-size="14" fill="#5c676c">0円（左は持ち出し、右は手元に残る）</text></svg><figcaption>仮の家の、10年間の収支の幅。このサイトの計算です。</figcaption></figure>'''
man=lambda v:f"約{v/10000:,.0f}万円"
page("life.html","口之津の暮らしと家｜通院、移動、水道、家と土地","口之津の通院、移動、水道、家と土地について、いまの状態と、公表されている推計や計画を出典付きで並べます。",f'''
<h1>口之津の暮らしと家</h1>
<p class="lead">通院、移動、水道、家と土地について、いまの状態と、公表されている推計や計画を並べます。町だけの数字がないものは、市や国の数字です。</p>
{three("要点",[("土地200平方メートルの値段",f"{L1[0]/10000:.0f}<small>万円</small> → {L1[1]/10000:.0f}<small>万円</small>",f"町内2地点の高いほうの2026年と2036年。いまの下落が続いた場合の計算{c(41)}"),("木造100平方メートルを壊す費用",f"{DLO}〜{DHI}<small>万円</small>",f"市内の見積もりの例と、国の標準額からの計算{c(43,44)}"),("医師の平均年齢","65.5<small>歳</small>",f"南島原市、2025年6月の記事{c(30)}")])}
<table class="vs"><thead><tr><th></th><th>いま</th><th>推計と目標</th></tr></thead><tbody>
<tr><th>通院</th><td>市内の医師は約50人、平均65.5歳{c(30)}</td><td>10年後の平均は75歳を超える（医師会長の話）{c(30)}</td></tr>
<tr><th>移動</th><td>路線バスと、予約制の乗り合い{c(28,32)}</td><td>国の目標は、2030年度に無人の車を1万台{c(33)}</td></tr>
<tr><th>水道</th><td>使う人は市内で37,219人（2024年度）{c(51)}</td><td>30,100人（2034年度）{c(51)}</td></tr>
<tr><th>家</th><td>市の住宅の18.51%が空き家（2023年）{c(40)}</td><td>市の人口は37,903人から2035年に30,488人へ{c(28)}</td></tr></tbody></table>
<nav class="toc" aria-label="目次"><a href="#doctor">通院</a><a href="#move">買い物と移動</a><a href="#water">水道</a><a href="#build">家を直す</a><a href="#asset">家と土地</a></nav>

<h2 id="doctor">通院</h2>
<p>2025年6月の記事では、市内の医師は約50人、平均年齢は65.5歳でした。医師会長は、10年後には平均が75歳を超えると話しています。{c(30)}隣の加津佐町では、2022年から23年にかけて医院が二つ閉まり、医療機関がなくなりました。{c(31)}市でただ一つだった小児科の医院も、2025年3月に閉じています。{c(28)}</p>
<p>一方で、口之津町では2025年10月、開業から35年の医院を40歳の医師が引き継ぎました。島原市の産婦人科に勤めていた人で、引き継ぎを仲介する会社を通じてつながったそうです。{c(31)}市も2025年4月から、開業に最大5千万円、引き継ぎに最大3,500万円を補助しています。{c(30)}</p>
<p>市では2023年10月に85歳以上が3,844人いて、2035年には市民の半分以上が65歳以上になる見込みです。{c(29)}</p>

<h2 id="move">買い物と移動</h2>
<p>市の公共交通は路線バスだけで、利用者が減って路線を保つのが難しくなっています。{c(28)}それを補うのが、予約制の乗り合い「チョイソコ」です。月曜から土曜の9時から17時、一般は1回300円で、加津佐・口之津エリアの停留所まで行けます。日曜、祝日、夜は走りません。{c(32)}</p>
<p>国は、無人の車を2030年度に1万台にする目標を立てています。{c(33)}口之津での自動運転やドローン配達の計画は、今回の資料では確認できませんでした。</p>

<h2 id="water">水道</h2>
<p>市の99.9%に水道が届いています。ただ、もとの簡易水道の地域では施設の老朽化が著しく、維持費が経営を圧迫しています。{c(28)}市の計画では、水道を使う人は2024年度の37,219人から、2034年度には30,100人に減ります。一方、水道管は約881kmあり、集落が点在しているため1人あたりの管が長くなっています。{c(51)}</p>
<details><summary>水道の料金と水漏れ</summary>
<p>2024年度は、水を届けるのにかかる費用の65.0%しか料金で賄えていませんでした。料金は2025年4月に上がり、市は今後も定期的な見直しが必要だとしています。{c(51)}</p>
<p>つくった水のうち、料金になったのは70.8%です。市は、古い管からの水漏れを主な原因に挙げています。{c(51)}</p></details>

<h2 id="build">家を直す</h2>
<p>2025年4月から、木造2階建ての家で、柱や屋根などの半分を超えて直すような大きな工事には、着工前の建築確認が必要になりました。{c(36)}古い家を大きく直すときは、手続きの時間と費用が前より増えます。台所や窓だけの工事が、すべてこれに当たるわけではありません。</p>
<h2 id="asset">家と土地</h2>
<h3>仮の家で、10年間を比べる</h3>
<p>土地200平方メートル、木造100平方メートル、築45年で、まだ住める家を仮に置きました。口之津で売る、貸す、壊すときの費用を当てはめると、次のようになります。</p>
{optfig}
<p>住み続ける場合の約{abs(OPT[0][1]):.0f}万円は、税金と修理の費用です。同じくらいの広さの貸家は、口之津町で月4万5千円で出ていました。{c(53)}10年借りると{RENT10:.0f}万円です。</p>
<details><summary>計算に使った数字</summary>
<p>税金は年2万円としました。土地の評価額を基準地価の7割、建物の評価額を100万円と仮に置き、住宅用の土地の特例と税率1.4%{c(55)}を当てはめた値を丸めています。修理は年20万円です。木造の修繕費の累計は、築30〜34年の411万円から築45〜49年の718万円へ増えており、{c(52)}15年で約300万円という差から置きました。</p>
<p>貸す場合は、最初の手直しに100万円かかり、10年のうち半分から全部の期間が埋まるとしました。売る場合は、仲介手数料を上限の33万円、{c(54)}荷物の片付けを30万円としています。家のままの売値は30万〜300万円{c(42)}です。</p>
<p>壊す費用は185万〜360万円です。低いほうは先の見積もりの例、高いほうは木造1平方メートルあたり36,000円という国の標準額{c(44)}に100平方メートルを掛けました。土地は{LAND:.0f}万円で売れるとし、空き家で10年持つ場合は{L1[1]/10000:.0f}万円に下がるとしました。空き家の手入れと保険は年5万円です。</p>
<p>手直し、片付け、手入れ、建物の評価額は、資料ではなくこのサイトの仮定です。まだ住める家を考えているので、解体の補助は入れていません。売れた利益への税金、水道などの使用料、家賃の管理費も入れていません。</p></details>
<h3>土地の値段</h3>
<p>口之津町の住宅地の基準地価は、2026年に二つの地点で1平方メートル13,000円と8,000円でした。1年でそれぞれ2.26%、1.96%下がっています。{c(41)}同じ割合で下がり続けた場合、200平方メートルの土地は10年で2割ほど安くなります。</p>
<details><summary>土地の値段の計算</summary><table><thead><tr><th>地点</th><th class="r">2026年</th><th class="r">2036年</th></tr></thead><tbody>
<tr><td>丙（口之津車庫前の近く）</td><td class="r">{man(L1[0])}</td><td class="r">{man(L1[1])}</td></tr>
<tr><td>乙（高台の住宅地）</td><td class="r">{man(L2[0])}</td><td class="r">{man(L2[1])}</td></tr></tbody></table>
<p class="note">このサイトの計算です。地価は目安で、この値段で買い手がつくという意味ではありません。道の幅、斜面、浸水や土砂の危険でも変わります。</p></details>
<p>売りに出ている値段はもっと低い場合があります。2026年12月25日に見た不動産サイトでは、口之津町の家が土地つきで30万円から300万円でした。{c(42)}これは売り手の希望額で、売れた値段ではありません。</p>
<h3>壊す費用と比べる</h3>
<p>2024年の記事には、市内の空き家になった実家の解体に185万円の見積もりが出て、市の補助74万円を使った例があります。{c(43)}市の補助は、おおむね1年以上使われておらず、危険と判定された空き家が対象で、上限は80万円です。2026年度の受付は、11月16日の時点で終わっていました。{c(49)}</p>
<p>町内の住宅地の一つ（口之津町乙）は、200平方メートルで約160万円です。この例の解体の見積もり185万円を下回ります。</p>
<h3>空き家と人口</h3>
<p>市の住宅の18.51%は、2023年の時点で空き家でした。{c(40)}人口の見通しは2025年の37,903人から2035年の30,488人へ減ります。{c(28)}</p>
<details><summary>家を直すときの補助</summary>
<p>空き家バンクに登録した家を移住者に売ったり貸したりする場合、改修費と片付けに上限100万円の補助があります。{c(50)}2022年の案内なので、今の条件は市に確かめてください。</p></details>
<h3>空き家と相続の決まり</h3>
<details><summary>空き家にしたとき、壊したときの固定資産税</summary>
<p>手入れされていない空き家として市から勧告を受けると、土地の固定資産税を6分の1などに軽くする特例が外れます。{c(45)}家を壊して更地にしたときも、この特例はなくなります。ただ、仮の家のように土地の評価が低ければ、増える額は多くても年2万円ほどで、建物の税はなくなります。</p></details>
<p>相続した不動産は、知った日から3年以内に名義を変える登記が義務になりました。2024年3月以前の相続で名義がそのままの家は、2027年3月31日が期限です。正当な理由なく怠ると、10万円以下の過料の対象になります。{c(46)}</p>
<details><summary>国に引き取ってもらう制度と、売るときの税の特例</summary>
<p>相続した土地を国に引き取ってもらう制度もありますが、建物が残っていると使えません。{c(47)}1981年5月31日以前に建った家を相続して売る場合には、条件が合えば利益から最大3,000万円を引ける税の特例があり、いまの期限は2027年12月31日です。{c(48)}</p></details>
<p class="note">土地と仮の家の計算はこのサイトによるもので、町や市の見解ではありません。口之津でのオンライン診療や移動販売の状況は、今回の資料では確認できませんでした。税金、登記、売買の判断は、市役所、法務局、税務署、専門家に確かめてください。</p>''')

page("sources.html","出典と注意｜口之津 港のあと、港のこれから","このサイトで使った資料の一覧、試算の計算方法、地図のデータについて。",'''
<h1>出典と注意</h1><p>2026年12月に確認した資料です。開館時間や料金は変わることがあるので、出かける前に公式の案内を確かめてください。</p><ol>'''+"".join(f'<li id="s{num(i)}"><a href="{html.escape(u)}">{t}</a></li>' for i,(t,u) in enumerate(SRC,1) if i not in DROP)+f'''</ol>
<h2>資料で食い違うところ</h2><p>灯台が点灯した年は1880年（明治13年）とする資料が多く、それに従いました。与論島からの移住者の人数と時期も、資料によって違います。</p>
<h2>高校の数字</h2><p>口加高校の生徒数と、2026年3月の卒業生77人の行き先は、民間の学校情報サイトの集計です。2026年12月26日に調べたところ、<a href="https://rokaro123.my.canva.site/top">学校の公式サイト</a>の「R８年度進路状況」は開けませんでした。同じサイトの前年度の資料と、長崎大3人、長崎県立大7人などの2025年の合格者数は一致しています。生徒数を学校や県の資料で確かめることは、まだできていません。</p>
<h2>人口の試算</h2><p>低いほうは 4,247人 × 31,219 ÷ 38,786（南島原市の2035年と2025年の推計人口、2018年推計）、高いほうは 4,247人 × 5,367 ÷ 6,286（口之津町の2015年と2005年の国勢調査人口）で、どちらも百人単位に丸めています。国の推計には2023年の新しい版があり、市の減り方は2025年の37,903人から2035年の30,488人で、割合はほぼ同じです。町単位の推計は公表資料から見つけられませんでした。</p>
<h2>土地の値段の計算</h2><p>「暮らしと家」の表は、2026年の基準地価に200平方メートルを掛け、2026年の下落率が10年続くとして計算し、1万円単位に丸めました。仮の家の10年比較の前提は、同じページの「計算に使った数字」に書いています。</p>
<h2>写真</h2><p>次の写真は、再利用が認められているものをWikimedia Commonsから借り、大きさと形式だけを変えて載せています。1912年の港の写真は、印刷の枠がある端を切り取りました。CC BY-SAの写真は、縮小版も同じライセンスで使えます。</p><ul>{"".join(f"<li>{cap(f)}</li>" for f in PH if PH[f][5])}</ul>
<h2>地図</h2><p>背景は<a href="https://maps.gsi.go.jp/development/ichiran.html">地理院タイル</a>、場所の位置と道順は<a href="https://www.openstreetmap.org/copyright">© OpenStreetMap contributors</a>のデータを使っています。距離は地図上の計算で、現地で歩いて確かめたものではありません。</p>''')


# ---------- 404、sitemap ----------
page("404.html","ページが見つかりません｜口之津 港のあと、港のこれから","お探しのページは見つかりませんでした。",'''<h1>ページが見つかりません</h1>
<p>アドレスが変わったか、間違っている可能性があります。</p><p><a href="index.html">いまの口之津（トップページ）へ</a></p>''','<base href="/kuchinotsu/"><meta name="robots" content="noindex">')
UPDATED="2026-12-26"
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f'<url><loc>{URL}{"" if f=="index.html" else f}</loc><lastmod>{UPDATED}</lastmod></url>' for f,_ in NAV)+'</urlset>\n')
