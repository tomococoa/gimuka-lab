"""書類パックの紹介ページ(pack.html / pack-taigu.html)の本文。build.py から読み込まれる。"""
import build_ui as ui

def gallery(keys, main):
    big = f'<a class="gbig" href="assets/img/{main}.webp">{ui.img(main, eager=True)}</a>'
    small = "".join(f'<a href="assets/img/{k}.webp"><span>{ui.img(k)}</span><i>{cap}</i></a>' for k, cap in keys)
    return f'<div class="gallery">{big}<div class="gthumbs">{small}</div><p class="note">画像は収録書類の一部です。見本の文字入れと、ぼかしを加えています。</p></div>'

def buybox(key, h1, badge, lead):
    p = ui.PACKS[key]
    li = "".join(f"<li>{x}</li>" for x in p["items"])
    return f"""<div class="buybox"><p class="fusen">{badge}</p><h1>{h1}</h1><p class="lead2">{lead}</p><ul class="ticks">{li}</ul>
<p class="price xl"><b>{p['price']}</b><span>税込・買い切り / 全{p['files']}ファイル</span></p>
<a class="btn buy wide" href="{p['booth']}"{p['attr']} rel="noopener" data-cta="pack-top">BOOTHで購入する({p['price']})</a>
<ul class="facts"><li>入金の確認後、すぐにダウンロード</li><li>クレジットカード・PayPay・コンビニ・銀行などで支払い</li><li>Word / Excel / PowerPointで編集できます</li></ul></div>"""

def buyend(key, where="pack-end"):
    p = ui.PACKS[key]
    return f"""<section class="band buyend"><div class="in"><div><h2>{p['name']}</h2><p class="price xl"><b>{p['price']}</b><span>税込・買い切り / 全{p['files']}ファイル</span></p></div><a class="btn buy wide" href="{p['booth']}"{p['attr']} rel="noopener" data-cta="{where}">BOOTHで購入する</a></div></section>"""

def faq(items):
    return '<section class="in narrow sect"><h2 class="big">購入前によくある質問</h2><div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div></section>"

COMMON_FAQ = [
 ("購入はどこで行いますか?", "BOOTH(ピクシブ株式会社が運営するマーケット)で行います。カートに入れて支払うと、BOOTHの購入履歴からいつでもダウンロードできます。支払い方法の最新の内容はBOOTHの画面でご確認ください。"),
 ("Wordがなくても使えますか?", "Word・Excel・PowerPointで作っています。互換ソフトでも開けますが、表の幅や改ページがずれることがあります。"),
 ("複数の店舗で使えますか?", "購入した事業所内での利用に限ります。書類そのものの再販売や再配布はできません。"),
 ("返品はできますか?", "ダウンロード商品のため、購入後の返品・返金はお受けできません。先に無料ツールと見本をご確認ください。"),
]

def crumb(name): return f'<div class="in"><p class="crumb"><a href="./">トップ</a> &gt; <a href="./#packs">書類パック</a> &gt; {name}</p></div>'
def other(key):
    return f'<section class="in sect"><h2 class="big">もう1つの書類パック</h2><div class="one">{ui.pack_card(key, "pack-other")}</div></section>'

KASUHARA = crumb("カスハラ対策 完全版パック") + '<section class="in product">' + gallery([("k-ledger", "実施記録台帳(Excel)"), ("k-warning", "警告文・出入り禁止通知(Word)"), ("k-slide", "研修スライド(PowerPoint)"), ("k-policy", "基本方針(Word)")], "k-manual") + buybox("kasuhara", "カスハラ対策 完全版パック", "2026年10月の義務化に対応", "指針10項目の「実施」と「記録」に必要な書類を、すぐ使える形でまとめました。社名などを入れて、自社に合わせて直して使います。") + """</section>
<section class="band tint"><div class="in"><h2 class="big">作る手間が、直す手間に変わります</h2>
<div class="swap">
<div><p>業種ごとの判断基準や対応トークを調べて、マニュアルに書き起こす</p><b>11業種のWordから1つ選び、〔 〕を自社の内容に直す</b></div>
<div><p>相談を受けてから、何を記録すべきかを考える</p><b>相談記録票と事実確認シートの欄を、上から埋める</b></div>
<div><p>研修の資料とテストを、店の営業の合間に作る</p><b>スライド11枚を約30分で説明し、受講記録に名前を残す</b></div>
</div></div></section>
<section class="in sect"><h2 class="big">収録内容</h2>
<div class="scroll"><table class="clean"><tr><th>書類</th><th>形式</th><th>指針の対応項目</th></tr>
<tr><td>カスハラ対策基本方針(社外公表・掲示用)</td><td><span class="ft w">Word</span></td><td>①</td></tr>
<tr><td>業種別 カスハラ対応マニュアル(11業種/判断基準・対応トーク・打ち切り基準)</td><td><span class="ft w">Word</span></td><td>②④⑤</td></tr>
<tr><td>就業規則・ハラスメント防止規程への追記条文例</td><td><span class="ft w">Word</span></td><td>①⑨⑩</td></tr>
<tr><td>相談窓口設置要領・相談窓口担当者向け対応手順</td><td><span class="ft w">Word</span></td><td>③④⑨</td></tr>
<tr><td>カスハラ相談・対応記録票/事実確認シート</td><td><span class="ft x">Excel</span></td><td>⑤</td></tr>
<tr><td>被害従業員へのケア チェックリスト</td><td><span class="ft x">Excel</span></td><td>⑥</td></tr>
<tr><td>再発防止報告書</td><td><span class="ft x">Excel</span></td><td>⑦</td></tr>
<tr><td>悪質ケース対処:警告文・出入り禁止通知・録音録画告知の掲示文(<a href="kasuhara-keikokubun.html">書き方の解説</a>)</td><td><span class="ft w">Word</span></td><td>⑧</td></tr>
<tr><td>従業員研修スライド+理解度テスト</td><td><span class="ft p">PowerPoint</span> <span class="ft w">Word</span></td><td>②④ 望ましい取組</td></tr>
<tr><td>措置実施記録台帳(いつ・誰に・何を周知/研修したか)・研修受講記録</td><td><span class="ft x">Excel</span></td><td>①〜⑩の証跡</td></tr></table></div>
<p class="note">11業種:小売・販売店 / 飲食店 / 介護・福祉 / 医療機関・薬局 / 宿泊・観光 / コールセンター・電話窓口 / 不動産・管理会社 / 運輸・タクシー・物流 / 教育・保育・習い事 / BtoB・取引先対応 / その他のサービス業</p></section>
<section class="band tint"><div class="in narrow"><h2 class="big">無料ツールとの違い</h2>
<table class="clean cmp"><tr><th></th><th>無料ツール</th><th>完全版パック</th></tr>
<tr><td>基本方針・周知文・窓口のお知らせ・対応フロー</td><td>作れます</td><td>方針・窓口の要領・手順を収録</td></tr>
<tr><td>業種別の対応マニュアル</td><td>なし</td><td>11業種</td></tr>
<tr><td>相談記録・事実確認・再発防止の様式</td><td>なし</td><td>Excelで収録</td></tr>
<tr><td>警告文・出入り禁止通知</td><td>例文を記事で公開</td><td>Wordで収録</td></tr>
<tr><td>研修スライド・テスト・実施記録</td><td>なし</td><td>収録</td></tr></table>
<p>方針と周知文だけを先に整えたい場合は、<a href="kasuhara-tool.html#gen">無料の書類作成ツール</a>で足ります。相談を受けた後の対応や、行政から報告を求められたときの記録まで備えたい場合にパックをご検討ください。</p></div></section>
""" + faq([("届いたら、どの順番で使えばよいですか?", "基本方針に社名を入れて掲示し、自社の業種のマニュアルを配り、相談窓口を決めて知らせるところまでが最初の一歩です。その後に規程の追記、研修、実施記録と進めます。順番は「はじめにお読みください」に書いてあります。")] + COMMON_FAQ) + """
<div class="in narrow"><p class="note">※ 書類はひな形です。自社の実態にあわせて調整し、必要に応じて社会保険労務士・弁護士にご確認ください。購入・決済はBOOTH(pixiv)上で行われます。</p></div>
""" + buyend("kasuhara") + other("part")

TAIGU = crumb("待遇差の説明 実務パック") + '<section class="in product">' + gallery([("t-notice", "労働条件通知書の記入例(Word)"), ("t-check", "点検シート(Excel)"), ("t-slide", "店長研修スライド(PowerPoint)")], "t-example") + buybox("part", "パート・有期の待遇差の説明 実務パック", "2026年10月の法改正に対応", "「正社員と何が違うのですか」とパートさんに聞かれたとき、資料を見せて説明できる状態をつくる書類一式です。") + """</section>
<section class="band tint"><div class="in"><h2 class="big">作る手間が、直す手間に変わります</h2>
<div class="swap">
<div><p>手元の通知書のひな形に、何を書き足せばよいか調べる</p><b>新しい明示事項が入った通知書に、自社の条件を入れる</b></div>
<div><p>賞与や手当の違いの理由を、白紙から文章にする</p><b>記入例6種と文例集から近いものを選び、自社の事実に直す</b></div>
<div><p>店長ごとに、質問されたときの答えがばらばらになる</p><b>想定問答20と研修スライド9枚で、答え方をそろえる</b></div>
</div></div></section>
<section class="in sect"><h2 class="big">収録内容(全25ファイル)</h2>
<div class="scroll"><table class="clean"><tr><th>フォルダ</th><th>入っている書類</th><th>形式</th></tr>
<tr><td><b>00 進め方</b></td><td>いつ、どの書類を使うかの一覧(進め方ガイド)、はじめにお読みください</td><td><span class="ft w">Word</span></td></tr>
<tr><td><b>01 労働条件の明示</b></td><td>労働条件通知書(パート・有期用)、記入例、追加のお知らせ(別紙)、契約更新時のお知らせ、掲示・配布用の周知文</td><td><span class="ft w">Word</span></td></tr>
<tr><td><b>02 待遇の点検</b></td><td>待遇差点検シート(24項目、判定は自動、記入例・見直し計画つき)</td><td><span class="ft x">Excel</span></td></tr>
<tr><td><b>03 説明書</b></td><td>ひな形、記入例6種(飲食店・小売・介護・事務の契約社員・製造/倉庫・定年後再雇用)、理由の文例集(避けたい言い方と直し方つき)</td><td><span class="ft w">Word</span></td></tr>
<tr><td><b>04 説明当日</b></td><td>対応マニュアル、想定問答集20、申出書、受付・説明記録・通知書確認台帳</td><td><span class="ft w">Word</span> <span class="ft x">Excel</span></td></tr>
<tr><td><b>05 規程・制度</b></td><td>就業規則・パート就業規則の追記条文例、正社員転換制度のお知らせ、意見アンケート</td><td><span class="ft w">Word</span></td></tr>
<tr><td><b>06 店長研修</b></td><td>スライド9枚(発表者メモつき)、理解度テスト(解答付き)</td><td><span class="ft p">PowerPoint</span> <span class="ft w">Word</span></td></tr></table></div></section>
<section class="band tint"><div class="in narrow"><h2 class="big">無料で手に入るものとの違い</h2>
<p>厚生労働省も、労働条件通知書や説明書の基本様式を無料で公開しています。このサイトの<a href="taigusa-tool.html">無料の作成ツール</a>でも、説明書の下書きまで作れます。</p>
<p>パックは、記入例、理由の文例、待遇の点検、当日の対応、研修までをひと続きにしたものです。対象のパートさんが1〜2人で、違いも少ない場合は、無料の様式とツールで足りることがあります。</p>
<p><a class="btn ghost" href="taigusa-tool.html" data-cta="pack-free">先に無料ツールを試す</a></p></div></section>
""" + faq([("4月の契約更新に間に合いますか?", "進め方ガイドに、更新までにいつ、どの書類を使うかをまとめています。点検シートで違いを洗い出してから、説明書と通知書を作る順番です。"),
 ("点検シートで、違法かどうか分かりますか?", "分かりません。判定は、どの待遇から確認するとよいかの目安です。待遇差が適法か違法かを判断するものではないため、迷うものは都道府県労働局や社会保険労務士・弁護士にご相談ください。")] + COMMON_FAQ) + """
<div class="in narrow"><p class="note">※ 収録書類はひな形で、記入例は架空の会社のものです。自社の事実に合わせた修正が必要です。2026年12月時点の法令・指針をもとに作成しています。法的な助言や、行政対応・紛争の結果を保証するものではありません。購入・決済はBOOTH(pixiv)上で行われます。</p></div>
""" + buyend("part") + other("kasuhara")
