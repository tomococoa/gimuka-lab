// 義務化対応ラボ:カスハラ対策 診断・書類自動作成(すべてブラウザ内で処理。入力内容は外部に送信されません)
const BOOTH_URL = "https://gyomu-tmpl-lab.booth.pm/items/9317655";
const INDUSTRIES = {
  retail:{name:"小売・販売店",cust:"お客様",ex:["商品と無関係な要求や長時間の居座り","返品・交換条件を大きく超える要求","土下座や謝罪文の強要","店舗・従業員を撮影してSNSに晒すと脅す行為"],sp:["レジ・売場にカスハラ対応方針を掲示する","防犯カメラ・録音可能な電話機の活用を周知する","応援を呼ぶ合図(呼出しコード)を決めておく"]},
  food:{name:"飲食店",cust:"お客様",ex:["大声での罵倒・威圧","過度な無料サービス・返金の要求","従業員への身体接触やつきまとい","SNS・口コミでの事実無根の誹謗中傷"],sp:["ホールと厨房で応援の合図を決めておく","閉店後の居座り・待ち伏せへの対処を決める","口コミサイトへの削除依頼手順を整える"]},
  care:{name:"介護・福祉",cust:"利用者・ご家族",ex:["職員への暴言・暴力・セクシュアルハラスメント","契約外サービスの強要","深夜・休日の執拗な電話","職員個人の連絡先を聞き出す行為"],sp:["重要事項説明書・契約書にハラスメント条項を入れる","訪問は原則複数名、または事前の情報共有を行う","ケアマネ・行政との連携手順を定める"]},
  medical:{name:"医療機関・薬局",cust:"患者・ご家族",ex:["待ち時間を理由とした暴言・威嚇","診療方針に関する執拗な要求","医療従事者へのセクシュアルハラスメント","診療拒否を口実にした脅迫"],sp:["院内掲示で暴言・暴力への方針を明示する","警察OBや警備との連携、非常通報ボタンを整備する","応招義務との関係(正当な事由)を院内で確認する"]},
  hotel:{name:"宿泊・観光",cust:"宿泊客・お客様",ex:["過度なアップグレード・返金要求","客室での従業員へのセクシュアルハラスメント","泥酔状態での暴言・器物損壊","口コミ評価を盾にした脅し"],sp:["宿泊約款に迷惑行為時の契約解除を明記する","夜間のワンオペ対応を避ける体制をつくる","フロントに録音・録画中の掲示を行う"]},
  call:{name:"コールセンター・電話窓口",cust:"お客様",ex:["人格を否定する暴言","1時間を超える長時間の拘束","同じ要求を繰り返す執拗な架電","担当者の個人名・個人情報の要求"],sp:["通話録音のアナウンスを導入する","通話時間の上限とエスカレーション基準を定める","切電してよい基準と切電トークを決める"]},
  realestate:{name:"不動産・管理会社",cust:"入居者・お客様",ex:["深夜の呼び出し・執拗な電話","管理範囲外の対応の強要","来店時の威圧・居座り","担当者への脅迫や侮辱"],sp:["管理委託契約の範囲を説明資料にまとめる","緊急対応窓口と通常窓口を分ける","訪問時は2名対応または事前報告を徹底する"]},
  transport:{name:"運輸・タクシー・物流",cust:"乗客・荷主・お客様",ex:["乗務員への暴言・暴力","運賃支払いの拒否・不当な値引き要求","荷待ちや契約外作業の強要(取引先)","ドライブレコーダー映像の削除要求"],sp:["車内・営業所に方針と録画中の掲示を行う","乗務員から本部への緊急通報手順を定める","取引先に対する申入れ窓口を一本化する"]},
  edu:{name:"教育・保育・習い事",cust:"保護者・利用者",ex:["教職員・保育士への長時間の苦情","SNSでの誹謗中傷","個人携帯への執拗な連絡","不当な要求(担当変更・謝罪の強要等)"],sp:["保護者対応は原則複数名・時間を区切って行う","連絡手段を公式の窓口に限定する","入園・入会時の約款に迷惑行為の条項を入れる"]},
  btob:{name:"BtoB・取引先対応(IT・製造・建設など)",cust:"取引先",ex:["契約範囲を著しく超える無償対応の要求","担当者への人格否定・恫喝","深夜・休日の執拗な連絡","発注を盾にした不当な要求"],sp:["契約書・SOWに範囲と連絡時間を明記する","取引先ハラスメントの相談を営業任せにしない","必要に応じ取引先の事業主に協力を求める"]},
  other:{name:"その他のサービス業",cust:"お客様",ex:["暴言・威嚇・脅迫","契約内容を著しく超える要求","長時間の拘束・執拗な言動","従業員を撮影してSNSに投稿する行為"],sp:["店舗・受付に方針を掲示する","一人で対応させない体制をつくる","悪質な場合の警察通報基準を決める"]}
};
const CHECKS = [
 ["カスハラに毅然と対応し、従業員を守るという方針を決め、社内に周知している","指針①:方針の明確化・周知"],
 ["何がカスハラに当たるか、上司への報告・一人で対応させない・警察への通報などの対処内容を従業員に周知している","指針②:対処内容の周知"],
 ["カスハラの相談窓口(担当者)をあらかじめ決め、従業員に知らせている","指針③:相談窓口の設置"],
 ["判断に迷う相談でも、窓口担当者が適切に対応できるようにしている(マニュアル・研修など)","指針④:窓口の適切な対応"],
 ["カスハラの相談があったとき、事実関係を迅速・正確に確認する手順がある","指針⑤:事実確認"],
 ["被害を受けた従業員へのケア(配置変更・休暇・メンタル面の配慮など)の手順がある","指針⑥:被害者への配慮"],
 ["再発防止策(対応の見直し・共有・研修など)を講じる仕組みがある","指針⑦:再発防止"],
 ["特に悪質なケース(脅迫・暴力など)で警察通報・警告文・出入り禁止等を行う方針を決めている","指針⑧:悪質ケースへの対処"],
 ["相談者のプライバシーを守る措置を決め、そのことを従業員に周知している","指針⑨:プライバシー保護"],
 ["相談したことを理由に不利益な取扱いをしないことを定め、周知している","指針⑩:不利益取扱いの禁止"]
];
function $(id){return document.getElementById(id)}
function esc(s){return String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]))}

function renderChecks(){
  const box=$("checks"); if(!box) return;
  box.innerHTML=CHECKS.map((c,i)=>`<label class="check"><input type="checkbox" id="c${i}"><span>${esc(c[0])}<small>${esc(c[1])}</small></span></label>`).join("");
}
function diagnose(){
  const ng=CHECKS.map((c,i)=>$("c"+i).checked?null:c).filter(Boolean);
  const r=$("diagResult");
  if(ng.length===0){r.className="result good";r.innerHTML="<b>10項目すべて対応済みです。</b><br>実施した記録(周知日・研修記録・相談記録)を残しておくと、行政から報告を求められたときに安心です。";}
  else{r.className="result bad";r.innerHTML=`<b>未対応:${ng.length}項目 / 10項目</b><ul>${ng.map(c=>`<li>${esc(c[1])}</li>`).join("")}</ul><a href="#gen">下の「書類を自動作成」</a>で、方針・周知文・相談窓口のお知らせ・対応フローを今すぐ作れます(無料)。${ng.some(c=>/指針[④⑤⑥⑦⑧]/.test(c[1]))?`<br>④〜⑧で使う相談記録票・事実確認シート・警告文・研修スライドは、<a href="pack.html" data-cta="diag">有料の書類パック</a>に入っています。`:""}`;}
  if(window.gtag) gtag("event","kasuhara_diagnose",{missing:ng.length});
  r.scrollIntoView({behavior:"smooth",block:"nearest"});
}

function val(id,d){const v=($(id)&&$(id).value||"").trim();return v||d}
function buildDocs(){
  const co=val("co","株式会社〇〇"),ceo=val("ceo","代表取締役 〇〇 〇〇"),ind=INDUSTRIES[val("ind","other")]||INDUSTRIES.other;
  const desk=val("desk","総務部 〇〇(内線〇〇)"),deskTel=val("deskTel","電話〇〇-〇〇〇〇-〇〇〇〇 / メール〇〇@〇〇"),date=val("date",new Date().toLocaleDateString("ja-JP",{year:"numeric",month:"long",day:"numeric"}));
  const cu=ind.cust;
  const policy=`カスタマーハラスメントに対する基本方針

${co}

1. 基本的な考え方
当社は、${cu}からのご意見・ご要望を真摯に受け止め、より良いサービスの提供に努めます。一方で、${cu}からの言動のうち、社会通念上許容される範囲を超え、従業員の就業環境を害するもの(カスタマーハラスメント)に対しては、従業員の人権と安全を守るため、組織として毅然と対応します。

2. カスタマーハラスメントの定義
${cu}等の言動であって、その要求の内容や手段・態様が社会通念上相当な範囲を超え、それにより従業員の就業環境が害されるものをいいます。正当なご意見やご指摘はこれに当たりません。

3. 対象となる行為の例
・身体的な攻撃(暴行・傷害)、精神的な攻撃(脅迫・中傷・名誉毀損・侮辱・暴言)
・威圧的な言動、土下座の要求、継続的・執拗な言動
・拘束的な行動(不退去・居座り・監禁)、長時間の電話・面談の強要
・差別的・性的な言動、従業員個人への攻撃・要求
・商品・サービスと無関係な要求、合理的理由のない謝罪・返金・補償の要求
・従業員を撮影し、SNS等に無断で投稿する行為
(当業種で想定される例:${ind.ex.join("/")})

4. カスタマーハラスメントへの対応
上記の行為が認められた場合、当社は対応をお断りし、以後のお取引をお断りする場合があります。悪質と判断した場合は、警察・弁護士等と連携し、厳正に対処します。

5. 社内の取り組み
・本方針の従業員への周知・啓発
・相談窓口の設置と、相談者のプライバシー保護
・対応マニュアルの整備と研修の実施
・被害を受けた従業員へのケアと再発防止

${date}
${co}
${ceo}`;

  const notice=`【社内周知】カスタマーハラスメントへの対処について

従業員各位
${date}
${co}

当社は「カスタマーハラスメントに対する基本方針」を定めました。${cu}からの言動でお困りのときは、次のとおり対応してください。

1. 一人で抱え込まない
・カスハラと感じたら、すぐに上司(責任者)に報告してください。
・可能な限り一人で対応せず、複数名で対応します。必要に応じて上司が対応を代わります。
・電話・面談が長時間に及ぶ場合は、上司の判断で対応を打ち切ります。

2. 身の危険を感じたら
・暴力・脅迫・器物損壊など身の危険がある場合は、ためらわず110番通報してください。会社が責任を持って対応します。

3. 記録を残す
・日時、場所、相手、言動の内容、対応者を記録し、上司・相談窓口に共有してください。録音・録画は可能な範囲で行ってください。

4. 当業種での具体的な取り組み
${ind.sp.map(s=>"・"+s).join("\n")}

5. 相談窓口
・窓口:${desk}
・連絡先:${deskTel}
・相談内容や相談者のプライバシーは守られます。
・相談したこと、事実確認に協力したことを理由に、解雇その他の不利益な取扱いを受けることはありません。`;

  const desknote=`カスタマーハラスメント相談窓口のお知らせ

${cu}からの言動により、つらい思いをしたとき、判断に迷ったときは、一人で悩まずにご相談ください。
「これってカスハラ?」と迷う段階でも構いません。

■ 相談窓口:${desk}
■ 連絡先:${deskTel}
■ 相談方法:面談・電話・メール(匿名での相談も受け付けます)

■ 安心して相談できるように
・相談内容と相談者の情報は、必要な範囲の担当者以外には開示しません。
・相談したこと、事実確認に協力したことを理由とする不利益な取扱いは一切ありません。
・相談の後は、事実確認・あなたへのケア・再発防止まで会社が責任を持って対応します。

${co}`;

  const flow=`カスタマーハラスメント発生時の対応フロー

【STEP1 現場での初期対応】
・まずは丁寧に事実・要望を確認する(正当なクレームかを見極める)
・カスハラの兆候(暴言・威圧・長時間化・不当要求)があれば、上司に報告し複数名で対応
・身の危険がある場合は直ちに110番

【STEP2 対応の打ち切り】
・要求が不当な場合は、できないことを明確に伝える
・長時間化した場合、上司の判断で「これ以上の対応はいたしかねます」と伝えて終了
・退去を求めても応じない場合は警察に通報

【STEP3 報告・相談(当日中)】
・対応記録を作成し、相談窓口(${desk})へ報告

【STEP4 事実確認(速やかに)】
・当事者・目撃者から聴き取り、録音・録画・記録を確認

【STEP5 被害者へのケア】
・休憩・配置転換・休暇・産業医等によるメンタルケアを検討

【STEP6 悪質ケースへの措置】
・警告文の送付、出入り禁止、取引停止、弁護士への相談、法的措置

【STEP7 再発防止】
・事例を社内で共有し(個人が特定されない形で)、対応手順・研修を見直す`;
  return {policy,notice,desknote,flow};
}
let DOCS={},CUR="policy";
const LABEL={policy:"① 基本方針(掲示・公表用)",notice:"② 社内周知文",desknote:"③ 相談窓口のお知らせ",flow:"④ 対応フロー"};
function generate(){
  DOCS=buildDocs();
  $("out").style.display="block";
  $("tabs").innerHTML=Object.keys(LABEL).map(k=>`<button class="${k===CUR?"on":""}" onclick="show('${k}')">${LABEL[k]}</button>`).join("");
  show(CUR);
  $("out").scrollIntoView({behavior:"smooth"});
  if(window.gtag) gtag("event","kasuhara_generate");
}
function show(k){CUR=k;$("doc").textContent=DOCS[k];[...$("tabs").children].forEach((b,i)=>b.className=Object.keys(LABEL)[i]===k?"on":"");}
function copyDoc(){navigator.clipboard.writeText(DOCS[CUR]).then(()=>{$("copied").textContent="コピーしました";setTimeout(()=>$("copied").textContent="",2000)})}
function wordDoc(all){
  const keys=all?Object.keys(LABEL):[CUR];
  const body=keys.map(k=>{const lines=DOCS[k].split("\n");return `<h1 style="font-size:16pt;text-align:center">${esc(lines[0])}</h1>`+lines.slice(1).map(l=>`<p style="margin:0 0 4pt;font-size:10.5pt">${esc(l)||"&nbsp;"}</p>`).join("")}).join('<br style="page-break-before:always" clear="all">');
  const html=`<html xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word"><head><meta charset="utf-8"><title>カスハラ対策書類</title><style>body{font-family:"游明朝","MS Mincho",serif}</style></head><body>${body}</body></html>`;
  const blob=new Blob(["﻿",html],{type:"application/msword"});
  const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=all?"カスハラ対策書類一式.doc":LABEL[CUR].replace(/[①-④ ()()・]/g,"")+".doc";a.click();
}
function printDoc(){const w=window.open("","_blank");w.document.write(`<html><head><meta charset="utf-8"><title>${esc(LABEL[CUR])}</title></head><body style="font-family:serif;white-space:pre-wrap;line-height:1.8;padding:24px">${esc(DOCS[CUR])}</body></html>`);w.document.close();w.focus();w.print();}
document.addEventListener("DOMContentLoaded",()=>{
  renderChecks();
  const sel=$("ind"); if(sel){sel.innerHTML=Object.entries(INDUSTRIES).map(([k,v])=>`<option value="${k}">${v.name}</option>`).join("");}
  document.querySelectorAll("a[data-booth]").forEach(a=>a.href=BOOTH_URL);
  // どの位置の案内が押されたかをアナリティクスに送る(個人の情報は送らない)
  document.addEventListener("click",e=>{const a=e.target.closest&&e.target.closest("a[data-cta]");if(a&&window.gtag)gtag("event","cta_click",{place:a.dataset.cta,to:a.getAttribute("href"),from:location.pathname});});
  // スマホ下部の案内:少し読み進めたら出し、フッターでは隠す
  const bar=$("mbar"),ft=document.querySelector("footer.site");
  if(bar&&ft){let end=false;const up=()=>bar.classList.toggle("on",scrollY>500&&!end);
    new IntersectionObserver(x=>{end=x[0].isIntersecting;up()}).observe(ft);addEventListener("scroll",up,{passive:true});}
});
