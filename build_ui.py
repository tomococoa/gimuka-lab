"""サイト共通の見た目(ヘッダー・フッター・書類パックの案内・記事の横の欄)。build.py から読み込まれる。
パックを増やすとき:PACKS に1つ足し、記事ごとの案内文は HOOKS に足す。HOOKS に無い記事は theme の標準の案内が自動で入る。"""
import re

CSS_V = "1224a"
JS_V = "1224a"

HEAD = """<!DOCTYPE html>
<html lang="ja"><head><script async src="https://www.googletagmanager.com/gtag/js?id=G-VL9S5NE377"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-VL9S5NE377');</script><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="{ogtype}"><meta property="og:url" content="{url}"><meta property="og:image" content="https://gimukalab.com/assets/ogp.png"><meta property="og:site_name" content="義務化対応ラボ"><meta property="og:locale" content="ja_JP"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#ffffff">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/style.css?v=""" + CSS_V + """">{ld}</head><body>
<header class="site"><div class="in"><a class="logo" href="./"><img src="assets/icon.svg" alt="" width="30" height="30">義務化対応<span>ラボ</span></a>
<nav class="gnav" aria-label="メインメニュー"><a href="./#tools">無料ツール</a><a href="kasuhara-gimuka.html">カスハラ対策</a><a href="part-yuki-2026.html">待遇差の説明</a><a href="gimuka-calendar.html">義務化カレンダー</a></nav>
<a class="hbtn" href="./#packs" data-cta="header">書類パック</a>
<details class="mnav"><summary aria-label="メニューを開く"><i></i><i></i><i></i></summary><nav aria-label="メニュー"><a href="./#tools">無料ツール</a><a href="kasuhara-gimuka.html">カスハラ対策の解説</a><a href="part-yuki-2026.html">パート・有期の待遇差の解説</a><a href="toriteki-hacchu.html">取適法(旧下請法)の解説</a><a href="gimuka-calendar.html">義務化カレンダー</a><a href="pack.html">カスハラ対策 完全版パック</a><a href="pack-taigu.html">待遇差の説明 実務パック</a><a href="pack-sekuhara.html">求職者等セクハラ防止パック</a></nav></details></div></header>
<main{maincls}>"""

FOOT = """{cta}</main><footer class="site"><div class="in"><div class="fcols">
<div><a class="logo" href="./"><img src="assets/icon.svg" alt="" width="26" height="26">義務化対応<span>ラボ</span></a><p>中小企業・店舗の法改正対応をかんたんにするための民間の情報サイトです。国や自治体が運営するサイトではありません。掲載情報は公表資料をもとに作成していますが、個別の判断は専門家にご相談ください。</p></div>
<div><b>無料ツール</b><a href="kasuhara-tool.html">カスハラ対策の診断・書類作成</a><a href="taigusa-tool.html">待遇差の説明書の作成</a><a href="gimuka-calendar.html">中小企業の義務化カレンダー</a></div>
<div><b>書類パック</b><a href="pack.html">カスハラ対策 完全版パック</a><a href="pack-taigu.html">待遇差の説明 実務パック</a><a href="pack-sekuhara.html">求職者等セクハラ防止パック</a><a href="https://gyomu-tmpl-lab.booth.pm/items/9578589" rel="noopener">事務所向け 商用ライセンス版</a></div>
<div><b>サイトについて</b><a href="privacy.html">プライバシーポリシー・運営者情報</a><a href="https://sumahodailab.com/">姉妹サイト:スマホ代ラボ(スマホ料金の比較・診断)</a><a href="https://tedorilabo.com/">姉妹サイト:手取りラボ(年収の手取り計算)</a></div>
</div></div></footer>{bar}{scripts}</body></html>"""

IMG = {  # assets/img の見本画像(作り方は gimuka-assets/build_site_images.py)
    "k-manual": (680, 901, "業種別の対応マニュアル(飲食店)の見本"),
    "k-policy": (680, 901, "カスハラ対策基本方針の見本"),
    "k-warning": (680, 901, "警告文・出入り禁止通知の見本"),
    "k-ledger": (860, 340, "措置実施記録台帳(Excel)の見本"),
    "k-slide": (760, 428, "従業員研修スライドの見本"),
    "t-example": (680, 983, "待遇差の説明書の記入例の見本"),
    "t-notice": (680, 983, "労働条件通知書の記入例の見本"),
    "t-check": (860, 395, "待遇差点検シート(Excel)の見本"),
    "t-slide": (760, 428, "店長研修スライドの見本"),
    "s-rule": (680, 983, "採用活動等における行動ルールの見本"),
    "s-notice": (680, 983, "求職者へのお知らせ文例集の見本"),
    "s-ledger": (860, 356, "求職者等からのセクハラ相談 記録票(Excel)の見本"),
    "s-slide": (760, 428, "面接官・リクルーター研修スライドの見本"),
}

def img(key, cls="", eager=False, alt=None):
    w, h, a = IMG[key]
    c = f' class="{cls}"' if cls else ""
    lazy = "" if eager else ' loading="lazy"'
    return f'<img src="assets/img/{key}.webp" width="{w}" height="{h}" alt="{a if alt is None else alt}"{c}{lazy} decoding="async">'

PACKS = {
    "kasuhara": dict(page="pack.html", name="カスハラ対策 完全版パック", price="4,980円", files=20,
        booth="https://gyomu-tmpl-lab.booth.pm/items/9317655", attr=" data-booth", imgs=("k-ledger", "k-warning", "k-manual"),
        lead="相談を受けた後の記録、警告文、従業員研修まで。指針10項目の「実施」と「記録」に使う書類がそろいます。",
        items=["業種別の対応マニュアル 11業種(Word)", "相談記録票・事実確認・再発防止・実施記録台帳(Excel)", "警告文・出入り禁止通知・掲示文(Word)", "研修スライド11枚と理解度テスト(PowerPoint / Word)"]),
    "part": dict(page="pack-taigu.html", name="パート・有期の待遇差の説明 実務パック", price="3,980円", files=25,
        booth="https://gyomu-tmpl-lab.booth.pm/items/9479876", attr="", imgs=("t-check", "t-notice", "t-example"),
        lead="「正社員と何が違うのですか」と聞かれたとき、資料を見せて説明できる状態をつくる一式です。",
        items=["説明書のひな形と、業種・雇用形態別の記入例6種(Word)", "新しい明示事項が入った労働条件通知書(Word)", "24項目の点検シート。判定の目安は自動で表示(Excel)", "理由の文例集・想定問答20・店長研修スライド"]),
    "sekuhara": dict(page="pack-sekuhara.html", name="求職者等セクハラ防止 規程・周知文パック", price="1,980円", files=12,
        booth="https://gyomu-tmpl-lab.booth.pm/items/9578487", attr="", imgs=("s-slide", "s-notice", "s-rule"),
        lead="面接・インターン・OB/OG訪問のルールを決めて、社員と応募者の両方に知らせるための一式です。",
        items=["採用活動等における行動ルール(時間・場所・体制・連絡手段)(Word)", "求職者向けお知らせ文例5種・OB/OG訪問の届出書(Word)", "規程の追記条文例・窓口対応マニュアル(Word)", "相談記録票・台帳(Excel)、面接官研修スライド9枚(PowerPoint)"]),
}

# 記事の途中に入れる案内。(見本画像, 見出し, 本文)。見出しは「その記事を読んでいる人の次の手間」に合わせる。
HOOKS = {
    "kasuhara-gimuka.html": ("k-ledger", "④〜⑧の記録票と様式は、もう手元にありますか?", "方針と周知文は無料ツールで作れます。相談記録票、事実確認シート、警告文、研修スライド、実施記録台帳は、20ファイルの書類パックにまとめました。"),
    "gyoshu.html": ("k-manual", "自分の業種のマニュアルを、Wordで受け取る", "11業種それぞれに、判断基準、対応トーク、打ち切りの目安を入れた対応マニュアルがあります。〔 〕を自社の内容に直して配れます。"),
    "kasuhara-kenshu.html": ("k-slide", "研修スライドを一から作らなくて済みます", "約30分で進められるスライド11枚、○×10問の理解度テスト(解答付き)、100名分の受講記録が入っています。"),
    "kaigo-kasuhara.html": ("k-manual", "介護・福祉用の対応マニュアルが入っています", "起こりやすい事例、対応の6ステップ、対応トークをまとめたWordのマニュアルです。相談記録票や研修スライドとセットで使えます。"),
    "inshoku-kasuhara.html": ("k-manual", "飲食店用の対応マニュアルを、店舗に配れる形で", "判断基準、対応トーク、打ち切りと110番の目安が入ったWordのマニュアルです。店頭の掲示文や相談記録票もセットです。"),
    "iryo-kasuhara.html": ("k-manual", "医療機関・薬局用の対応マニュアルが入っています", "判断基準と対応トークのマニュアルに、院内掲示文、録音・録画の告知文、相談記録票をあわせた書類一式です。"),
    "kasuhara-keikokubun.html": ("k-warning", "警告文と出入り禁止通知を、Wordのまま使う", "〔 〕に日付と事実を入れて仕上げる文書テンプレートです。出す前の記録に使う相談記録票と事実確認シートも入っています。"),
    "kasuhara-jorei.html": ("k-ledger", "「いつ、誰に、何をしたか」を1枚に残す", "指針の10項目ごとに、実施日と証跡の保管場所を書き込む記録台帳(Excel)が入っています。方針、マニュアル、研修もまとめてそろいます。"),
    "kyushokusha-sekuhara.html": ("s-rule", "③の「採用活動のルール」を、Wordで1枚に", "時間・場所・体制・連絡手段・OB/OG訪問のルール、採用ページや面接案内に載せるお知らせ文例5種、規程の追記条文例、面接官研修スライドまで12ファイルです。"),
    "part-yuki-2026.html": ("t-example", "4月の契約更新までに使う書類を、まとめてそろえる", "新しい明示事項が入った通知書、説明書の記入例6種、点検シート、当日の想定問答まで25ファイルです。進め方ガイドの順に使えます。"),
    "part-tsuchisho.html": ("t-notice", "新しい一文が入った労働条件通知書を、Wordで", "パート・有期用の通知書と記入例に加えて、渡しそびれた人への別紙、契約更新時のお知らせ、掲示用の周知文が入っています。"),
    "taigusa-setsumeisho.html": ("t-example", "自社に近い記入例を見ながら書けます", "飲食、小売、介護、事務の契約社員、製造・倉庫、定年後再雇用の6種類です。避けたい言い方と直し方がわかる、理由の文例集もついています。"),
    "part-teate.html": ("t-check", "24項目の点検を、Excelで一気に", "待遇ごとに違いの有無を選ぶと、確認の順番の目安が自動で出ます。見直し計画の欄と、記入例もついています。"),
}
DEFAULT_HOOK = {
    "kasuhara": ("k-manual", "記録や研修の書類まで、まとめてそろえる", "11業種の対応マニュアル、相談記録票、警告文、研修スライドなど、Word / Excel / PowerPointの20ファイルです。"),
    "part": ("t-example", "説明書の記入例から当日の問答まで、まとめてそろえる", "労働条件通知書、説明書の記入例6種、点検シート、想定問答、店長研修スライドの25ファイルです。"),
    "sekuhara": ("s-notice", "求職者へのお知らせ文を、そのまま使える形で", "採用ページ・案内メール・インターン初日・OB/OG訪問・大学向けの5種類です。行動ルールや規程の追記条文例もまとめています。"),
}

def fan(keys, eager=False):
    """見本を重ねて見せる。最後の画像がいちばん手前。"""
    return '<div class="fan" aria-hidden="true">' + "".join(img(k, eager=eager, alt="") for k in keys) + "</div>"

def pack_card(key, where, h="h3"):
    p = PACKS[key]
    li = "".join(f"<li>{x}</li>" for x in p["items"])
    return f"""<div class="pcard"><a class="pvis" href="{p['page']}" data-cta="{where}-img" tabindex="-1" aria-hidden="true">{fan(p['imgs'])}</a>
<div class="pbody"><{h}>{p['name']}</{h}><p>{p['lead']}</p><ul class="ticks">{li}</ul>
<div class="pbuy"><p class="price"><b>{p['price']}</b><span>税込・買い切り / 全{p['files']}ファイル</span></p><a class="btn buy" href="{p['page']}" data-cta="{where}">中身の見本を見る</a></div></div></div>"""

LICENSE_URL = "https://gyomu-tmpl-lab.booth.pm/items/9578589"  # 第4弾 商用ライセンス版(BOOTH)

def packs_section(where, title, lead):
    return f"""<section class="band packs" id="packs"><div class="in"><h2 class="big">{title}</h2><p class="blead">{lead}</p>
<div class="pgrid">{"".join(pack_card(k, where) for k in PACKS)}</div>
<p class="center">社会保険労務士・コンサルタントの事務所向けに、3つのパックを顧問先へ提供できる<a href="{LICENSE_URL}" rel="noopener" data-cta="{where}-license">商用ライセンス版(29,800円)</a>もあります。</p>
<p class="note center">書類パックは義務化対応ラボが作成し、BOOTHで販売している有料のひな形集です。内容は自社に合わせて直してお使いください。</p></div></section>"""

def inline_pack(fn, theme):
    """記事の途中の案内。theme が None の記事には入れない。"""
    if theme not in PACKS: return ""
    p = PACKS[theme]; key, h, t = HOOKS.get(fn, DEFAULT_HOOK[theme])
    return f"""<aside class="inpack"><a class="ivis" href="{p['page']}" data-cta="mid-img" tabindex="-1" aria-hidden="true"><span>{img(key, alt="")}</span></a><div><p class="ih">{h}</p><p>{t}</p><p class="ibtn"><a class="btn buy" href="{p['page']}" data-cta="mid">中身の見本を見る</a><span>{p['price']}(税込)・有料のひな形集</span></p></div></aside>
"""

FREE = {
    "kasuhara": ("kasuhara-tool.html#gen", "無料で方針・周知文を作る", "まずは無料で、基本方針と周知文から", "業種を選んで会社名を入れると、基本方針、社内周知文、相談窓口のお知らせ、対応フローの4種類ができます。登録不要で、入力内容は外部に送信されません。"),
    "sekuhara": ("kyushokusha-sekuhara.html#s5", "無料でチェックする", "まずは無料で、11項目のセルフチェックから", "指針の11項目のうち、自社でできていないものが分かります。登録不要で、入力内容は外部に送信されません。"),
    "part": ("taigusa-tool.html", "無料で説明書を作る", "まずは無料で、説明書の下書きから", "待遇ごとに「違いがあるか」を選ぶと、説明書と労働条件通知書の追記文ができます。注意が必要な差には印がつきます。登録不要で、入力内容は外部に送信されません。"),
}

def bottom_cta(theme):
    if theme not in PACKS:
        return packs_section("bottom", "人を雇っている会社は、こちらの義務も", "2026年10月1日から、カスハラ対策、求職者等へのセクハラ防止、パート・有期の人への待遇差の説明の明示が必要になりました。")
    href, btn, h, t = FREE[theme]; p = PACKS[theme]
    return f"""<section class="band endcta"><div class="in"><div class="efree"><div><h2>{h}</h2><p>{t}</p></div><a class="btn" href="{href}" data-cta="bottom-free">{btn}</a></div><div class="one">{pack_card(theme, 'bottom', 'h2')}</div></div></section>"""

def sidebar(theme, toc):
    t = f'<nav class="stoc" aria-label="目次"><b>目次</b><ol>{toc}</ol></nav>' if toc else ""
    if theme not in PACKS:
        cards = "".join(f'<a class="smini" href="{PACKS[k]["page"]}" data-cta="side">{img(PACKS[k]["imgs"][-1], alt="")}<span><b>{PACKS[k]["name"]}</b>{PACKS[k]["price"]}(税込)・全{PACKS[k]["files"]}ファイル</span></a>' for k in PACKS)
        return f'<aside class="side"><div class="sticky"><div class="scard"><p class="sh">有料の書類パック</p>{cards}</div>{t}</div></aside>'
    p = PACKS[theme]; href, btn = FREE[theme][:2]
    return f"""<aside class="side"><div class="sticky"><div class="scard"><a href="{p['page']}" data-cta="side-img" tabindex="-1" aria-hidden="true">{fan(p['imgs'][1:])}</a><p class="sh">{p['name']}</p><p class="price"><b>{p['price']}</b><span>税込・全{p['files']}ファイル</span></p><a class="btn buy" href="{p['page']}" data-cta="side">中身の見本を見る</a><a class="sfree" href="{href}" data-cta="side-free">{btn}</a></div>{t}</div></aside>"""

def mobile_bar(theme, buy=False):
    """スマホの画面下に出る案内。buy=True はパックのページ用(BOOTHへ直接)。"""
    if theme not in PACKS: return ""
    p = PACKS[theme]
    if buy:
        return f'<div class="mbar no-print" id="mbar"><p><b>{p["price"]}</b>税込・全{p["files"]}ファイル</p><a class="btn buy" href="{p["booth"]}"{p["attr"]} rel="noopener" data-cta="bar-booth">BOOTHで購入する</a></div>'
    href, btn = FREE[theme][:2]
    return f'<div class="mbar no-print" id="mbar"><a class="btn ghost" href="{href}" data-cta="bar-free">無料で作る</a><a class="btn buy" href="{p["page"]}" data-cta="bar">書類パックの見本</a></div>'

WIDE = {"gimuka-calendar.html"}  # 横に長い表があるページ。横の欄を出さず、幅いっぱいに使う

def layout_article(fn, body, theme, crumb, related, plain=False):
    """本文に目次用の id と途中の案内を入れ、横の欄をつける。"""
    heads = []
    def tag(m):
        attrs, text = m.group(1), m.group(2)
        mid = re.search(r'id="([^"]+)"', attrs); i = mid.group(1) if mid else f"s{len(heads) + 1}"
        heads.append((i, re.sub(r"<[^>]+>", "", text)))
        new = "" if mid else f' id="{i}"'
        return f'<h2{attrs}{new}>{text}</h2>'
    body = re.sub(r"<h2([^>]*)>(.*?)</h2>", tag, body, flags=re.S)
    if plain:
        return f'<div class="page"><article class="doc-page">{crumb}{body}{related}</article></div>'
    toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads) if len(heads) > 2 else ""
    if heads:
        if toc:
            body = body.replace(f'id="{heads[0][0]}"', f'\0id="{heads[0][0]}"', 1)
            k = body.rindex("<h2", 0, body.index("\0")); body = (body[:k] + f'<details class="mtoc"><summary>目次({len(heads)}項目)</summary><ol>{toc}</ol></details>\n' + body[k:]).replace("\0", "")
        at = heads[min(len(heads) - 1, max(1, (len(heads) + 1) // 2))][0] if len(heads) > 1 else None
        if at:
            k = body.rindex("<h2", 0, body.index(f'id="{at}"', body.index("</details>") if toc else 0)); body = body[:k] + inline_pack(fn, theme) + body[k:]
    if fn in WIDE:
        return f'<div class="page wide"><article class="doc-page">{crumb}{body}{related}</article></div>'
    return f'<div class="page two-col"><article class="doc-page">{crumb}{body}{related}</article>{sidebar(theme, toc)}</div>'

def packs_one(key, where):
    """ツールのページ下に入れる1つ分の案内。"""
    h = {"kasuhara": "指針10項目を「全部」そろえるなら", "part": "点検から当日の説明までそろえるなら"}[key]
    t = {"kasuhara": "無料書類でカバーできるのは①②③の一部です。完全版パックは、相談対応・事実確認・被害者ケア・再発防止・悪質ケース対処・記録まで、10項目の実施に使う書類をまとめています。",
         "part": "無料で作れるのは説明書と追記文の下書きです。実務パックには、業種・雇用形態別の記入例、24項目の点検シート、想定問答、店長研修スライドまで入っています。"}[key]
    return f'<section class="band packs" id="pack"><div class="in"><h2 class="big">{h}</h2><p class="blead">{t}</p><div class="one">{pack_card(key, where)}</div></div></section>'

def after_tool(key):
    """書類ができあがった直後に出す案内。"""
    p = PACKS[key]
    h, t, k = {"kasuhara": ("次は、相談を受けたときの備えです", "できあがった4種類は、指針①②③の一部にあたります。相談記録票、事実確認シート、警告文、研修スライド、業種別マニュアルは書類パックにまとめています。", "k-ledger"),
               "part": ("次は、当日の説明と記録の準備です", "似た業種・雇用形態の記入例、想定問答20、24項目の点検シート、店長研修スライドは、実務パックにまとめています。", "t-example")}[key]
    return f'<aside class="inpack no-print"><a class="ivis" href="{p["page"]}" data-cta="result-img" tabindex="-1" aria-hidden="true"><span>{img(k, alt="")}</span></a><div><p class="ih">{h}</p><p>{t}</p><p class="ibtn"><a class="btn buy" href="{p["page"]}" data-cta="result">中身の見本を見る</a><span>{p["price"]}(税込)・有料のひな形集</span></p></div></aside>'
