"""トップページ(テーマの入口)とカスハラ対策ツールのページ本文。build.py から読み込まれる。
記事の一覧は build.py の ARTICLES から自動で作る。新しい記事は GROUPS に入れなくても「そのほか」に出る。"""
import build_ui as ui

GROUPS = [
 ("カスハラ・ハラスメント対策", ["kasuhara-gimuka.html", "gyoshu.html", "kasuhara-kenshu.html", "kasuhara-keikokubun.html", "kasuhara-jorei.html", "kaigo-kasuhara.html", "inshoku-kasuhara.html", "iryo-kasuhara.html", "kyushokusha-sekuhara.html"]),
 ("パート・有期の待遇差", ["part-yuki-2026.html", "part-tsuchisho.html", "taigusa-setsumeisho.html", "part-teate.html"]),
 ("取引・外注のルール", ["toriteki-hacchu.html"]),
]
SKIP = {"gimuka-calendar.html"}

I = {  # 自作のアイコン
 "talk": '<path d="M4 5h16v11H11l-5 4v-4H4z"/><path d="M12 8v4M12 14v.01"/>',
 "pair": '<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M2.5 20c0-4 2.4-6 5.5-6s5.5 2 5.5 6M15 14.4c3.6-.8 6.5 1.3 6.5 5.1"/>',
 "door": '<path d="M5 21V3h11v18M3 21h18"/><path d="M12.5 12v.01M19 8v13"/>',
 "deal": '<path d="M5 3h10l4 4v14H5z"/><path d="M9 11h6M9 15h6M9 7h2"/>',
}
def icon(k): return f'<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg>'

def articles_html(ARTICLES):
    used = {f for _, l in GROUPS for f in l} | SKIP
    rest = [f for f in ARTICLES if f not in used]
    out = ""
    for name, fns in GROUPS + ([("そのほか", rest)] if rest else []):
        lis = "".join(f'<li><a href="{f}"><b>{ARTICLES[f][0]}</b><span>{ARTICLES[f][1]}</span></a></li>' for f in fns if f in ARTICLES)
        out += f'<div class="agroup"><h3>{name}</h3><ul>{lis}</ul></div>'
    return out

def home_body(ARTICLES):
    return f"""<section class="hero home"><div class="in"><div class="htext">
<p class="fusen">2026年10月1日から、従業員が1人の会社も対象です</p>
<h1>中小企業・店舗の「義務化」対応を、無料ツールとひな形でかんたんに</h1>
<p>カスハラ対策と、パート・有期の人への待遇差の説明が、会社の規模を問わず義務になりました。書類の下書きは無料で、記録や研修の様式まで必要なら書類パックでそろいます。</p>
<div class="hcta"><a class="bigbtn" href="#tools" data-cta="hero-free"><i>登録不要</i><span>無料で書類を作る</span><small>入力内容は送信されません</small></a>
<a class="bigbtn buy" href="#packs" data-cta="hero"><i>見本を公開中</i><span>書類パックを見る</span><small>3,980円から(税込・買い切り)</small></a></div>
</div><div class="hvis" aria-hidden="true"><figure class="a">{ui.img("t-example", eager=True, alt="")}<figcaption class="fusen">説明書の記入例</figcaption></figure><figure class="b">{ui.img("k-manual", eager=True, alt="")}<figcaption class="fusen">業種別マニュアル</figcaption></figure><figure class="c">{ui.img("t-check", eager=True, alt="")}<figcaption class="fusen">点検シート</figcaption></figure></div></div></section>

<section class="in picker"><h2>当てはまるものはどれですか?</h2><div class="picks">
<a href="kasuhara-tool.html">{icon("talk")}<b>お客様や取引先の対応がある</b><span>カスハラ対策</span></a>
<a href="taigusa-tool.html">{icon("pair")}<b>パートや契約社員を雇っている</b><span>待遇差の説明</span></a>
<a href="kyushokusha-sekuhara.html">{icon("door")}<b>採用の面接やインターンを行う</b><span>求職者へのセクハラ防止</span></a>
<a href="toriteki-hacchu.html">{icon("deal")}<b>仕事を外注・業務委託している</b><span>取適法(旧下請法)</span></a>
</div></section>

<section class="in sect" id="tools"><h2 class="big">無料で書類を作る</h2><p class="blead">カスハラ対策の書類と待遇差の説明書は、できあがった下書きをその場でWordに保存できます。</p>
<div class="tgrid">
<a class="tool" href="kasuhara-tool.html" data-cta="tool"><div class="sheet" aria-hidden="true"><b>カスタマーハラスメントに対する基本方針</b><p>1. 基本的な考え方<br>当社は、お客様からのご意見・ご要望を真摯に受け止め、より良いサービスの提供に努めます。一方で、社会通念上許容される範囲を超え、従業員の就業環境を害するものに対しては、組織として毅然と対応します。</p></div><div class="tb"><h3>カスハラ対策の診断と書類作成</h3><p>指針10項目のチェックと、基本方針・社内周知文・相談窓口のお知らせ・対応フローの自動作成(11業種)</p><span class="go">診断・作成する</span></div></a>
<a class="tool" href="taigusa-tool.html" data-cta="tool"><div class="sheet" aria-hidden="true"><b>正社員との待遇の違いとその理由について</b><table><tr><th>待遇</th><th>正社員</th><th>あなた</th></tr><tr><td>賞与</td><td>年2回</td><td>寸志</td></tr><tr><td>通勤手当</td><td colspan="2">実費(同じ)</td></tr></table><p>違いがある理由:正社員は売上目標に責任を負い</p></div><div class="tb"><h3>パート・有期の待遇差の説明書</h3><p>正社員との違いを選ぶだけで説明書の下書きを作成。労働条件通知書に足す一文も一緒に</p><span class="go">説明書を作成する</span></div></a>
<a class="tool" href="kyushokusha-sekuhara.html" data-cta="tool"><div class="sheet" aria-hidden="true"><b>求職者等へのセクハラ防止 チェックリスト</b><p class="ck">面接・面談の場所と時間のルール<br>応募者も使える相談窓口<br>採用担当者への周知</p></div><div class="tb"><h3>求職者等へのセクハラ防止</h3><p>面接・インターンのルールづくりと、11項目のチェックリスト</p><span class="go">チェックする</span></div></a>
</div></section>

{ui.packs_section("home", "記録や研修まで、まとめてそろえるなら", "無料の下書きの先に必要になる書類を、Word・Excel・PowerPointでまとめました。どちらも中身の見本を公開しています。")}

<section class="in sect" id="calendar"><h2 class="big">施行日で見る「いまやること」</h2>
<ol class="tl">
<li class="done"><p class="d">2026年1月1日<i class="fusen">施行済み</i></p><ul><li><a href="toriteki-hacchu.html">取適法(旧下請法):発注書の明示・手形払いの禁止・価格協議への対応</a><span>外注・業務委託をする会社(資本金か従業員数の基準に当たる場合)</span></li></ul></li>
<li class="done now"><p class="d">2026年10月1日<i class="fusen">施行済み</i></p><ul><li><a href="kasuhara-gimuka.html">カスタマーハラスメント対策の義務化</a><span>労働者を1人でも雇う全事業主</span></li><li><a href="kyushokusha-sekuhara.html">求職者等へのセクハラ防止措置の義務化</a><span>労働者を1人でも雇う全事業主</span></li><li><a href="part-yuki-2026.html">パート・有期の労働条件通知書に、待遇差の説明を求められる旨を追記</a><span>パート・有期の人を雇う全事業主</span></li></ul></li>
<li><p class="d">2027年</p><ul><li><b>1月1日 個人事業者等の業務上災害の報告</b><span>一人親方などと同じ場所で作業する注文者など</span></li><li><b>10月 短時間の人の社会保険の適用拡大</b><span>厚生年金の被保険者36人以上の会社</span></li></ul></li>
<li><p class="d">2028年4月1日(予定)</p><ul><li><b>50人未満の事業場のストレスチェック</b><span>労働者50人未満の事業場</span></li></ul></li>
</ol><p><a class="btn ghost" href="gimuka-calendar.html">2026〜2028年の義務化カレンダーをすべて見る</a></p></section>

<section class="band tint"><div class="in"><h2 class="big">解説を読む</h2><div class="agrid">{articles_html(ARTICLES)}</div></div></section>

<section class="in sect about"><h2 class="big">このサイトについて</h2>
<p>義務化対応ラボは、法改正で新しく必要になった対応を、専任の人事・法務担当がいない中小企業や店舗でも進められるように、公表資料をもとに整理しているサイトです。</p>
<dl><div><dt>根拠を書いています</dt><dd>記事には、根拠にした法令や資料の名前を書いています。</dd></div><div><dt>入力内容は送信しません</dt><dd>無料ツールの処理は、すべてお使いのブラウザの中で行います。</dd></div><div><dt>書類はひな形です</dt><dd>自社の実態に合わせて直し、必要に応じて社会保険労務士・弁護士にご確認ください。</dd></div></dl></section>
<script>if(/^#(diag|gen)$/.test(location.hash))location.replace("kasuhara-tool.html"+location.hash);</script>
"""

def kasuhara_tool_body():
    s = open("_parts/kasuhara-tool.part", encoding="utf-8").read()
    return s.replace("<!--PACK-->", ui.packs_one("kasuhara", "tool")).replace("<!--PACK-IN-->", ui.after_tool("kasuhara"))
