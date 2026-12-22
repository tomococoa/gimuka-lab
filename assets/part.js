// 義務化対応ラボ:パート・有期 待遇差の説明書(すべてブラウザ内で処理。入力内容は外部に送信されません)
(function(){
const $=id=>document.getElementById(id);
if(!$("p_items")) return;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const val=(id,d)=>($(id).value||"").trim()||d;
const DIFF=[
 ["売上・利益などの数値目標に責任を負う","売上・利益などの数値目標に責任を負っている"],
 ["発注・在庫・金銭など、管理の仕事を担当する","発注・在庫・金銭などの管理業務を担当している"],
 ["クレームやトラブルの対応に責任を持つ","クレームやトラブルが起きたときの対応に責任を持っている"],
 ["部下・後輩の指導や評価を行う","部下・後輩の指導や評価を行っている"],
 ["会社が決めたシフトや残業に応じる必要がある","会社が指定するシフトや残業に応じる必要がある"],
 ["転居を伴う異動が実際にある","転居を伴う異動の対象であり、実際に行われている"],
 ["店舗・部署・職種の変更が実際にある","店舗・部署・職種の変更の対象であり、実際に行われている"]];
// lv: 3=原則として同じ扱いが求められる / 2=条件つきで同じ扱い / 1=違いに応じた差はありうる
const IT=[
 {k:"kihon",n:"基本給",lv:1,obj:"担当する仕事の内容や責任、能力・経験に応じて支払うもの",f:"例:月給22万円〜(時給換算 約1,300円〜)",p:"例:時給1,150円〜",r:"FULLは{DIFF}。この仕事の内容と責任の違いに応じて、金額に差を設けています。",w:"金額の幅と決め方の両方を書いてください。「総合的に決めている」だけでは足りないとされています。"},
 {k:"shoyo",n:"賞与",lv:1,obj:"会社の業績などへの貢献に報いるもの",f:"例:年2回、評価に応じて基本給の1〜2か月分",p:"例:年2回、一律1万〜3万円",r:"FULLは{DIFF}。貢献の内容と評価のしかたが異なるため、その違いに応じた支給としています。",w:"FULLには貢献にかかわらず全員に支給し、パート・有期の方には支給しない形は、ガイドラインで「問題となる例」とされています。"},
 {k:"taishoku",n:"退職金(退職手当)",lv:1,obj:"長期の勤続と功労に報いるもの",f:"例:勤続3年以上で、退職金規程により支給",p:"例:支給なし",r:"FULLは{DIFF}。長期の勤続と異動を前提とした制度のため、対象をFULLとしています。",w:"2026年10月の改正で新しく追加された項目です。目的がパート・有期の方にも当てはまるのに、均衡のとれた支給も基本給での見合いもない場合、不合理とされる可能性があります。長く勤めている方がいる場合は特に見直しを検討してください。"},
 {k:"yaku",n:"役職手当",lv:2,obj:"役職の内容と責任に応じて支払うもの",f:"例:店長 月3万円",p:"例:時間帯責任者 時給に50円加算",r:"役職の内容が異なります。FULLの役職者は{DIFF}。この違いに応じた金額としています。",w:"役職の内容が同じなら、同じ手当(短時間の方は労働時間に比例した額)が必要とされています。"},
 {k:"kaikin",n:"精皆勤手当・無事故手当",lv:2,obj:"出勤の確保や安全な業務の遂行を促すもの",f:"例:月5,000円",p:"例:支給なし",r:"〔次の事情が事実の場合だけ残してください〕欠勤がある場合、FULLは評価を下げて待遇に反映していますが、パート・有期の方には反映していません。その見合いの範囲で支給していません。",w:"業務の内容が同じ方には、同じ手当が必要とされています。無事故手当は改正で新しく追加されました。"},
 {k:"tsukin",n:"通勤手当",lv:3,obj:"通勤にかかる費用を補うもの",f:"例:定期券代の実費",p:"例:出勤日数×1日の往復交通費",r:"〔次の事情が事実の場合だけ残してください〕どちらも実費相当を支給しています。出勤日数が異なるため、FULLは定期券代、出勤日数の少ない方は日額での支給としています。",w:"同じ通勤手当の支給が求められます。支払い方の違い(定期代と日額)ではなく、支給しない・上限が低いといった差は見直しを検討してください。"},
 {k:"kazoku",n:"家族手当",lv:2,obj:"継続して勤務する人の生活を支えるもの",f:"例:扶養する子1人につき月5,000円",p:"例:支給なし",r:"〔次の事情が事実の場合だけ残してください〕今回の契約は期間が限られており、更新の予定がないため、対象としていません。",w:"契約の更新を繰り返しているなど、続けて働く見込みがある方には、同じ家族手当が必要とされています(改正で新設)。上の理由は、更新の予定が実際にない場合にしか使えません。"},
 {k:"jutaku",n:"住宅手当",lv:2,obj:"転居を伴う異動がある人の住宅費の負担を補うもの",f:"例:月1万円",p:"例:支給なし",r:"〔次の事情が事実の場合だけ残してください〕FULLには転居を伴う異動があり、住宅費の負担が大きくなるため支給しています。パート・有期の方には転居を伴う異動がないため、対象としていません。",w:"実際にはFULLにも転居を伴う異動を命じていない場合、この理由は「問題となる例」に当たります(改正で新設)。"},
 {k:"shokuji",n:"食事手当",lv:3,obj:"勤務の途中の食事にかかる費用を補うもの",f:"例:1勤務あたり200円",p:"例:支給なし",r:"〔次の事情が事実の場合だけ残してください〕勤務時間の途中に食事のための休憩がない勤務のため、対象としていません。",w:"途中に食事の休憩がある勤務の方には、同じ手当が求められます。"},
 {k:"kakyu",n:"夏季・冬季休暇",lv:3,obj:"心身の休息やリフレッシュのためのもの",f:"例:夏3日・冬4日(有給)",p:"例:付与なし",r:"〔次の事情が事実の場合だけ残してください〕繁忙期に限った短期間の契約のため、対象としていません。",w:"繁忙期だけの短期勤務でない方には、同じ休暇の付与が求められます(改正で新設)。該当しない場合は、理由を探すより休暇の付与を検討してください。"},
 {k:"keicho",n:"慶弔休暇",lv:3,obj:"冠婚葬祭のための時間を確保するもの",f:"例:本人の結婚5日、親族の死亡1〜5日(有給)",p:"例:勤務日の振替を基本とし、難しい場合に付与",r:"〔次の事情が事実の場合だけ残してください〕週の勤務日数が少ないため、勤務日の振替を基本とし、振替が難しい場合に休暇を付与しています。",w:"FULLと同じように出勤日が決まっている方には、同じ慶弔休暇が求められます。"},
 {k:"byoki",n:"病気休職・病気休暇",lv:2,obj:"療養に専念し、復帰できるようにするもの",f:"例:最長6か月、うち1か月は給与を保障",p:"例:契約期間の終わりまで取得可、無給",r:"〔次の事情が事実の場合だけ残してください〕契約期間に定めがあるため、休職できる期間を契約期間が終わる日までとしています。",w:"FULLに休職中の給与の保障がある場合、続けて働く見込みがある方には、同じ保障が必要とされています(改正で追加)。"},
 {k:"fukuri",n:"食堂・休憩室・更衣室などの利用",lv:3,obj:"働く環境を整えるもの",f:"例:利用可、食堂の割引あり",p:"例:利用可、割引なし",r:"(利用できる施設や料金に差がある場合は、その理由を具体的に書いてください)",w:"食堂・休憩室・更衣室は同じ利用を認める必要があります。料金や割引率にも不合理な差はつけられません(改正で明確化)。"},
 {k:"hosho",n:"永年勤続などの褒賞",lv:3,obj:"一定期間の勤続に報いるもの",f:"例:勤続10年で記念品と休暇3日",p:"例:対象外",r:"(勤続年数が同じ方に差がある場合は、その理由を具体的に書いてください)",w:"同じ期間勤めた方には、同じ褒賞が求められます(改正で新設)。"},
 {k:"kunren",n:"教育訓練",lv:2,obj:"仕事に必要な技能や知識を身につけるためのもの",f:"例:入社時研修3日、管理業務の研修",p:"例:入社時研修3時間(接客・レジ)",r:"担当する仕事の内容が異なるため、それぞれの仕事に必要な内容の研修を行っています。",w:"同じ仕事に必要な訓練は、同じように行う必要があります。"}];
$("p_diff").innerHTML=DIFF.map((d,i)=>`<label class="check"><input type="checkbox" id="pd${i}"><span>${esc(d[0])}</span></label>`).join("");
$("p_items").innerHTML=IT.map(t=>`<div class="pitem"><div class="phead"><b id="lb_${t.k}">${esc(t.n)}</b><select id="s_${t.k}" aria-labelledby="lb_${t.k}"><option value="none">制度がない(正社員にもない)</option><option value="same">正社員と同じ</option><option value="diff">違いがある</option></select></div><div class="pbody" id="b_${t.k}" hidden></div></div>`).join("");
const full=()=>val("p_full","正社員");
function reason(t){
  const ds=DIFF.filter((d,i)=>$("pd"+i).checked).map(d=>d[1]);
  let x=ds.length?ds.join("、")+"のに対し、パート・有期の方にはこうした責任や範囲がありません":"〔例:店舗の売上目標に責任を負っている〕のに対し、パート・有期の方は〔例:販売と品出しを担当し、目標の責任は負っていません〕";
  return t.r.replace("{DIFF}",x).replace(/FULL/g,full());
}
IT.forEach(t=>{
  $("s_"+t.k).addEventListener("change",e=>{
    const b=$("b_"+t.k),on=e.target.value==="diff";b.hidden=!on;
    if(on&&!b.dataset.ok){b.dataset.ok=1;
      b.innerHTML=`<p class="warnline lv${t.lv}">${t.lv===3?"原則、同じ扱いが求められる待遇です。":t.lv===2?"条件にあてはまる人には、同じ扱いが求められる待遇です。":"違いに応じた差はありえますが、具体的な説明が必要です。"}${esc(t.w.replace(/FULL/g,full()))}</p>
<label class="f" for="f_${t.k}">${esc(full())}の内容</label><input type="text" id="f_${t.k}" placeholder="${esc(t.f)}">
<label class="f" for="q_${t.k}">相手の方の内容</label><input type="text" id="q_${t.k}" placeholder="${esc(t.p)}">
<label class="f" for="o_${t.k}">待遇の目的</label><input type="text" id="o_${t.k}" value="${esc(t.obj)}">
<label class="f" for="r_${t.k}">違いがある理由(事実に合わせて直してください)</label><textarea id="r_${t.k}" rows="4"></textarea>
<button type="button" class="mini" id="m_${t.k}">STEP2の内容から文例を入れ直す</button>`;
      $("r_"+t.k).value=reason(t);
      $("m_"+t.k).addEventListener("click",()=>{$("r_"+t.k).value=reason(t)});}
  });
});
let H={},CUR="setsumei";
const LB={setsumei:"① 待遇差の説明書",tsuiki:"② 労働条件通知書の追記文",kiroku:"③ 説明の記録"};
const td='style="border:1px solid #888;padding:6px;vertical-align:top;font-size:10.5pt"',th='style="border:1px solid #888;padding:6px;background:#eef3f9;text-align:left;vertical-align:top;font-size:10.5pt"';
const br=s=>esc(s).replace(/\n/g,"<br>");
function build(){
  const co=val("p_co","〇〇株式会社"),to=val("p_to","〇〇 〇〇"),desk=val("p_desk","〇〇部 〇〇 〇〇"),tel=val("p_tel","〇〇〇-〇〇〇〇-〇〇〇〇"),F=full();
  const dt=new Date().toLocaleDateString("ja-JP",{year:"numeric",month:"long",day:"numeric"});
  const cmp=val("p_cmp","〔例:同じ店舗の販売職で、入社3年目までの"+F+"〕");
  const ds=DIFF.filter((d,i)=>$("pd"+i).checked).map(d=>d[0]);
  const st=k=>$("s_"+k).value;
  const df=IT.filter(t=>st(t.k)==="diff"),sm=IT.filter(t=>st(t.k)==="same");
  let h=`<p style="text-align:right">${dt}</p><p>${esc(to)} 様</p><p style="text-align:right">${esc(co)}<br>説明担当:${esc(desk)}(${esc(tel)})</p><h1 style="font-size:16pt;text-align:center">${esc(F)}との待遇の違いとその理由について</h1>
<p>あなた(${esc($("p_kind").value)})と${esc(F)}との待遇の違いの内容と理由を、次のとおりご説明します。分からない点は、上の担当者にお尋ねください。説明を求めたことを理由に、不利益な取扱いをすることはありません。</p>
<h2 style="font-size:13pt">1. 比較した${esc(F)}</h2><table style="border-collapse:collapse;width:100%"><tr><th ${th} width="28%">比較した${esc(F)}</th><td ${td}>${esc(cmp)}</td></tr><tr><th ${th}>選んだ理由</th><td ${td}>${esc($("p_near").value.replace(/正社員/g,F))}</td></tr><tr><th ${th}>仕事の内容・責任・配置転換などの違い</th><td ${td}>${ds.length?"次の点は、"+esc(F)+"だけにあてはまります。<br>"+ds.map(d=>"・"+esc(d)).join("<br>"):"〔仕事の内容・責任・配置転換などの範囲の違いを、具体的に書いてください〕"}</td></tr></table>
<h2 style="font-size:13pt">2. 違いがある待遇</h2>`;
  if(df.length) h+=df.map(t=>`<table style="border-collapse:collapse;width:100%;margin-bottom:10px"><tr><th ${th} colspan="2">${esc(t.n)}</th></tr><tr><th ${th} width="28%">待遇の目的</th><td ${td}>${br(val("o_"+t.k,"〇〇"))}</td></tr><tr><th ${th}>${esc(F)}</th><td ${td}>${br(val("f_"+t.k,"〇〇"))}</td></tr><tr><th ${th}>あなた</th><td ${td}>${br(val("q_"+t.k,"〇〇"))}</td></tr><tr><th ${th}>違いがある理由</th><td ${td}>${br(val("r_"+t.k,"〇〇"))}</td></tr></table>`).join("");
  else h+=`<p>違いのある待遇はありません。</p>`;
  h+=`<h2 style="font-size:13pt">3. ${esc(F)}と同じ待遇</h2><p>${sm.length?sm.map(t=>esc(t.n)).join("、")+"は、"+esc(F)+"と同じです。":"〔同じ待遇があれば書いてください〕"}</p><p>以上</p>`;
  const ts=`<h1 style="font-size:16pt;text-align:center">労働条件通知書に追記する文(パート・有期用)</h1><h2 style="font-size:13pt">「その他」欄に足す文</h2><p>次の窓口に対して、${esc(F)}との間の待遇の相違(内容・理由)等について説明を求めることができる。<br>窓口:${esc(co)} ${esc(desk)}(連絡先 ${esc(tel)})</p><p>雇用管理の改善等に関する事項に係る相談窓口:${esc(desk)}(連絡先 ${esc(tel)})</p><h2 style="font-size:13pt">すでに通知書を渡した人への別紙</h2><p>${esc(to)} 様</p><p>先にお渡しした労働条件通知書に、次の内容を追加してお知らせします。</p><p>・${esc(F)}との待遇の相違(その内容・理由)等について、次の窓口に説明を求めることができます。<br>窓口:${esc(desk)}(連絡先 ${esc(tel)})<br>・説明を求めたことを理由として、不利益な取扱いをすることはありません。</p><p>${dt}<br>${esc(co)}</p>`;
  const rows=["申出があった日","申出の方法(口頭・書面・メールなど)","知りたいと言われた待遇","説明した日時・場所","説明した人","使った資料","資料を渡したか(渡していない場合は理由)","質問と回答","持ち帰った質問と回答の期限","回答した日"];
  const ki=`<h1 style="font-size:16pt;text-align:center">待遇差の説明の記録</h1><p>会社名:${esc(co)}　説明を受けた人:${esc(to)} 様</p><table style="border-collapse:collapse;width:100%">${rows.map(r=>`<tr><th ${th} width="34%">${r}</th><td ${td}>&nbsp;${/質問|知りたい/.test(r)?"<br>&nbsp;<br>&nbsp;":""}</td></tr>`).join("")}</table><p style="font-size:9.5pt">※ 申出や説明の内容を、評価・シフト・契約更新の判断に使わないでください。</p>`;
  H={setsumei:h,tsuiki:ts,kiroku:ki};
  return df;
}
function show(k){CUR=k;$("p_doc").innerHTML=H[k];[...$("p_tabs").children].forEach(b=>b.className=b.dataset.k===k?"on":"")}
$("p_go").addEventListener("click",()=>{
  const df=build(),w3=df.filter(t=>t.lv===3),w2=df.filter(t=>t.lv===2);
  $("p_out").style.display="block";
  let w="";
  if(w3.length) w+=`<div class="result bad"><b>先に見直しを検討したい差:${w3.map(t=>esc(t.n)).join("、")}</b><br>ガイドラインで、原則として正社員と同じ扱いが求められている待遇です。支払い方の違いなど、文例のような事情があるかを確かめてください。</div>`;
  if(w2.length) w+=`<div class="result mid"><b>条件の確認が必要な差:${w2.map(t=>esc(t.n)).join("、")}</b><br>同じ仕事をしている、契約更新を繰り返しているなどの事情があると、同じ扱いが求められます。</div>`;
  if(!w) w=`<div class="result good">${df.length?"原則同じ扱いが求められる待遇の差は選ばれていません。書いた理由が事実に合っているかを確かめてください。":"違いのある待遇は選ばれていません。本当に差がないか、賃金規程や休暇の決まりをもう一度確かめてください。"}</div>`;
  $("p_warn").innerHTML=w;
  $("p_tabs").innerHTML=Object.keys(LB).map(k=>`<button type="button" data-k="${k}">${LB[k]}</button>`).join("");
  [...$("p_tabs").children].forEach(b=>b.addEventListener("click",()=>show(b.dataset.k)));
  show("setsumei");
  $("p_out").scrollIntoView({behavior:"smooth"});
  if(window.gtag) gtag("event","part_tool_generate");
});
const wrap=b=>`<html xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8"><title>待遇差の説明書</title><style>body{font-family:"游明朝","MS Mincho",serif;font-size:10.5pt;line-height:1.6}</style></head><body>${b}</body></html>`;
$("p_word").addEventListener("click",()=>{
  const html=wrap(Object.values(H).join('<br style="page-break-before:always" clear="all">'));
  const a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["\ufeff",html],{type:"application/msword"}));a.download="待遇差の説明書一式.doc";a.click();
});
$("p_copy").addEventListener("click",()=>navigator.clipboard.writeText($("p_doc").innerText).then(()=>{$("p_msg").textContent="コピーしました";setTimeout(()=>$("p_msg").textContent="",2000)}));
$("p_print").addEventListener("click",()=>{const w=window.open("","_blank");w.document.write(wrap(H[CUR]));w.document.close();w.focus();w.print()});
})();
