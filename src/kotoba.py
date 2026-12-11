# 「今日のことば」のデータと生成スクリプト
# 使い方: python3 src/kotoba.py  → public/index.html の <!--KOTOBA-->〜<!--/KOTOBA--> を更新
# 出典がはっきりしたものだけを載せる（作者不明の「名言」や、本人の言葉か確かめられないものは載せない）。
# 1件ごとに表示する日付 d（日本時間）を付ける。同じことば（q）は二度と使わない。10年以上、毎日ちがうことばを出す。
# 新しいことばはリストの末尾に、最後の日付の翌日の日付で追加する（定期作業「今日のことばの追加」が毎日行う）。
# トップページには「今日から先31日分」だけを埋め込む（ページを軽くするため）。全件はこのファイルに残す。
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# q=ことば, who=人物・書名, src=出典, m=意味（事務所の言葉で短く）
KOTOBA = [
    dict(d="2026-12-03", q="苟に日に新たに、日日に新たに、又日に新たなり。", who="『大学』", src="（殷の湯王が盥に刻んだ言葉）",
         m="今日は、昨日より新しい自分で。毎日が新しいスタートです。"),
    dict(d="2026-12-04", q="一燈を提げて暗夜を行く。暗夜を憂うること勿れ。只だ一燈を頼め。", who="佐藤一斎", src="『言志晩録』",
         m="先が見えない夜道でも、心配しすぎることはない。手にした一つの灯りを信じて、前へ進めばいい。"),
    dict(d="2026-12-05", q="為せば成る　為さねば成らぬ　何事も　成らぬは人の　為さぬなりけり", who="上杉鷹山", src="（伝）",
         m="やろうと決めれば、道は開ける。まずは一歩、動いてみましょう。"),
    dict(d="2026-12-06", q="窮すれば則ち変じ、変ずれば則ち通ず。", who="『易経』", src="繋辞下伝",
         m="行き詰まったときこそ、変わるとき。変われば、新しい道が通じます。"),
    dict(d="2026-12-07", q="大事をなさんと欲せば、小さなる事を怠らず勤むべし。小積もりて大となればなり。", who="二宮尊徳", src="『二宮翁夜話』",
         m="大きな夢も、今日の小さな一歩から。積み重ねは、必ず大きな力になります。"),
    dict(d="2026-12-08", q="まくとぅそーけー　なんくるないさ", who="沖縄のことわざ", src="",
         m="誠を尽くしていれば、きっとなんとかなる。まっすぐな心で、今日も元気にいきましょう。"),
    dict(d="2026-12-09", q="志有る者は事竟に成る。", who="『後漢書』", src="耿弇伝",
         m="強い志を持ち続ける人は、最後には必ずやりとげる。"),
    dict(d="2026-12-10", q="天の将に大任を是の人に降さんとするや、必ず先ず其の心志を苦しむ。", who="孟子", src="『孟子』告子下",
         m="大きな役目を任される人には、まず試練がやってくる。今の苦労は、次の大きな仕事への準備です。"),
    dict(d="2026-12-11", q="千里の行も足下に始まる。", who="老子", src="『老子』第64章",
         m="どんなに遠い道のりも、足もとの一歩から。今日の一歩が、ゴールにつながっています。"),
    dict(d="2026-12-12", q="青は之を藍より取りて、藍より青し。", who="荀子", src="『荀子』勧学",
         m="学び続ければ、師をも超えられる。人はいくつになっても伸びていきます。"),
    dict(d="2026-12-13", q="発憤しては食を忘れ、楽しみては以て憂いを忘れ、老いの将に至らんとするを知らず。", who="孔子", src="『論語』述而",
         m="夢中になれば食事も忘れ、楽しめば心配も忘れ、年をとることさえ気にならない。孔子が自分を語った言葉です。"),
    dict(d="2026-12-14", q="人一たびして之を能くすれば、己之を百たびす。", who="『中庸』", src="第二十章",
         m="人が一回でできるなら、自分は百回やればいい。あきらめなければ、必ずできるようになります。"),
    dict(d="2026-12-15", q="いちゃりばちょーでー", who="沖縄のことわざ", src="",
         m="一度出会えば、みな兄弟。今日の出会いも、きっとよいご縁になります。"),
    dict(d="2026-12-16", q="桃李言わざれども、下自ら蹊を成す。", who="『史記』", src="李将軍列伝",
         m="桃やすももは何も言わないのに、実を求めて人が集まり、木の下に自然と道ができる。誠実な人のもとには、自然と人が集まります。"),
    dict(d="2026-12-17", q="人に勝つ者は力有り、自ら勝つ者は強し。", who="老子", src="『老子』第33章",
         m="人に勝つのは力。けれど本当に強いのは、自分に勝てる人です。"),
    dict(d="2026-12-18", q="千日の稽古を鍛とし、万日の稽古を錬とす。", who="宮本武蔵", src="『五輪書』水の巻",
         m="毎日の稽古が、やがて本物の力になる。続けてきた日々は、決して無駄になりません。"),
    dict(d="2026-12-19", q="之を知る者は之を好む者に如かず。之を好む者は之を楽しむ者に如かず。", who="孔子", src="『論語』雍也",
         m="知っている人より、好きな人。好きな人より、楽しんでいる人がいちばん強い。今日も楽しんでいきましょう。"),
    dict(d="2026-12-20", q="少にして学べば、則ち壮にして為すこと有り。壮にして学べば、則ち老いて衰えず。老いて学べば、則ち死して朽ちず。", who="佐藤一斎", src="『言志晩録』",
         m="学ぶのに遅すぎることはない。何歳からでも、学びは人を若く、強くしてくれます。"),
    dict(d="2026-12-21", q="至誠にして動かざる者は、未だ之れ有らざるなり。", who="孟子", src="『孟子』離婁上",
         m="まごころを尽くせば、動かない人はいない。誠実さは、いちばんの力です。"),
    dict(d="2026-12-22", q="道は邇しと雖も行かざれば至らず。事は小なりと雖も為さざれば成らず。", who="荀子", src="『荀子』修身",
         m="近い道も歩けば着き、小さなことも手をつければ終わる。さあ、始めてみましょう。"),
    dict(d="2026-12-23", q="徳は孤ならず、必ず隣有り。", who="孔子", src="『論語』里仁",
         m="まっすぐに生きる人は、ひとりぼっちにならない。必ず仲間が現れます。"),
    dict(d="2026-12-24", q="天の時は地の利に如かず。地の利は人の和に如かず。", who="孟子", src="『孟子』公孫丑下",
         m="よい時機よりも、よい土地。よい土地よりも、人と人との和。人の力を合わせれば、どんなことも乗り越えられます。"),
    dict(d="2026-12-25", q="人間万事塞翁が馬", who="故事", src="『淮南子』人間訓より",
         m="悪いことが、よいことの始まりになることもある。うまくいかない日も、きっと次につながっています。"),
    dict(d="2026-12-26", q="よく行うは、よく言うに勝る。", who="ベンジャミン・フランクリン", src="『貧しいリチャードの暦』1737年",
         m="上手に語るより、しっかり行動するほうがずっと価値がある。今日も一つ、形にしていきましょう。"),
    dict(d="2026-12-27", q="天下のものの上手といへども、始めは不堪の聞えもあり、無下の瑕瑾もありき。", who="吉田兼好", src="『徒然草』第150段",
         m="名人と呼ばれる人も、はじめは下手だと言われ、ひどい失敗もしてきました。今うまくいかなくても大丈夫。続ける人が上手になっていきます。"),
    dict(d="2026-12-28", q="人生の最大幸福は職業の道楽化にある。", who="本多静六", src="『私の財産告白』",
         m="仕事を道楽のように楽しめるほど打ち込めたら、それがいちばんの幸せ。今日の仕事の中にも、楽しみを一つ見つけていきましょう。"),
    dict(d="2026-12-29", q="親から受け継いだものは、自ら努めて手に入れよ。そうしてはじめて、本当に自分のものになる。", who="ゲーテ", src="『ファウスト』第一部「夜」（ドイツ語原文からの訳）",
         m="受け継いだ知識や財産も、自分で学び、使ってこそ生きてきます。今日の一歩が、受け継いだものを自分の力に変えていきます。"),
    dict(d="2026-12-30", q="天は人の上に人を造らず人の下に人を造らずと言えり。", who="福沢諭吉", src="『学問のすすめ』初編",
         m="人はみな、生まれながらに上も下もない同じ立場。その先の道を開いていくのは、一人ひとりの学ぶ力です。"),
    dict(d="2026-12-31", q="初心忘るべからず。時々の初心忘るべからず。老後の初心忘るべからず。", who="世阿弥", src="『花鏡』奥段",
         m="始めたころの気持ちだけでなく、そのときどきの新しい一歩も大切に。いくつになっても、人は新しく始められます。"),
    dict(d="2027-01-01", q="天行は健なり。君子以て自ら彊めて息まず。", who="『易経』", src="乾卦 象伝",
         m="天は一日も休まず力強くめぐっています。新しい年も、その天にならって自分を励まし、一歩ずつ歩み続けていきましょう。"),
    dict(d="2027-01-02", q="積善の家には、必ず余慶有り。", who="『易経』", src="坤卦 文言伝",
         m="よいことを積み重ねていく家には、思いがけない喜びが訪れます。今日の小さな親切が、明日のご縁と幸せにつながっていきます。"),
    dict(d="2027-01-03", q="一苦一楽して相磨練し、練極まりて福を成す者は、其の福始めて久し。", who="洪自誠", src="『菜根譚』前集 第74項",
         m="苦しいときも楽しいときも、そのすべてが自分を磨いてくれます。磨きぬいてつかんだ幸せは、長く続く本物の幸せです。"),
    dict(d="2027-01-04", q="難しいから挑まないのではない。挑まないから難しいのだ。", who="セネカ", src="『ルキリウスへの手紙』第104書簡26節（ラテン語原文からの訳）",
         m="難しく見えるのは、まだ手をつけていないから。踏み出してみれば、思っていたより道は開けています。"),
    dict(d="2027-01-05", q="三人行えば、必ず我が師有り。其の善き者を択びて之に従い、其の善からざる者は之を改む。", who="孔子", src="『論語』述而",
         m="三人いれば、その中に必ず先生がいます。よいところは見習い、そうでないところは自分を見直すきっかけに。毎日の出会いが、自分を育ててくれます。"),
    dict(d="2027-01-06", q="心は、行いをさまたげるものの向きを変えて、目指すことの助けに変えてしまう。仕事をはばむものが仕事を進め、道をふさぐものが道を開く。", who="マルクス・アウレリウス", src="『自省録』第5巻20節（ギリシア語原文からの訳）",
         m="行く手に立ちはだかる壁も、見方を変えれば前へ進むための足場になります。思うようにいかない日こそ、次の一歩の材料が見つかります。"),
    dict(d="2027-01-07", q="稽古は強かれ、情識はなかれ。", who="世阿弥", src="『風姿花伝』序",
         m="稽古はとことん熱心に、そして「自分はこれでいい」という思い込みは持たずに。素直な心で学び続ける人が、いちばん伸びていきます。"),
    dict(d="2027-01-08", q="人は努めているかぎり、迷うものだ。", who="ゲーテ", src="『ファウスト』第一部「天上の序曲」（ドイツ語原文からの訳）",
         m="迷ったりつまずいたりするのは、前へ進もうとしている証です。迷いながらでも歩みを止めない人が、やがて自分の道を見つけていきます。"),
]

e = html.escape


def window(today=None):
    import datetime
    today = today or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date()
    start = (today - datetime.timedelta(days=1)).isoformat()
    end = (today + datetime.timedelta(days=31)).isoformat()
    w = [x for x in KOTOBA if start <= x["d"] <= end]
    return w or KOTOBA[-31:]


def check():
    qs = [x["q"] for x in KOTOBA]
    dup = {q for q in qs if qs.count(q) > 1}
    assert not dup, f"同じことばが重複しています: {dup}"
    ds = [x["d"] for x in KOTOBA]
    assert len(ds) == len(set(ds)), "同じ日付が重複しています"
    assert ds == sorted(ds), "日付の順に並べてください"


def section():
    w = window()
    k = w[0]
    data = json.dumps({x["d"]: [x["q"], x["who"], x["src"], x["m"]] for x in w}, ensure_ascii=False)
    return f'''<!--KOTOBA-->
<div class="kotoba" role="region" aria-labelledby="h-kotoba">
  <div class="kw">
    <p class="kh" id="h-kotoba"><span>今日のことば</span><time id="k-date"></time></p>
    <figure>
      <blockquote id="k-q">{e(k["q"])}</blockquote>
      <figcaption><span id="k-who">{e(k["who"])}</span><span id="k-src">{e(k["src"])}</span></figcaption>
      <p class="km" id="k-m">{e(k["m"])}</p>
    </figure>
  </div>
</div>
<script>
(()=>{{const K={data};
const now=new Date(Date.now()+9*3600e3);const ds=now.toISOString().slice(0,10);
let k=K[ds];if(!k){{const v=Object.values(K);k=v[Math.floor(now.getTime()/864e5)%v.length]}}
const $=id=>document.getElementById(id);$('k-q').textContent=k[0];$('k-who').textContent=k[1];$('k-src').textContent=k[2];$('k-m').textContent=k[3];
$('k-date').textContent=(now.getUTCMonth()+1)+'月'+now.getUTCDate()+'日';}})();
</script>
<!--/KOTOBA-->'''


CSS = '''/* 今日のことば */
.kotoba{background:var(--sea2);color:#fff;border-radius:12px;padding:14px 18px 14px 58px;position:relative;overflow:hidden}
.kotoba::before{content:"\\201C";position:absolute;left:12px;top:4px;font-family:"Shippori Mincho B1",serif;font-size:84px;line-height:1;color:rgba(242,164,143,.22);pointer-events:none}
.kh{display:flex;align-items:center;gap:8px;margin:0 0 4px;font-size:12px;letter-spacing:.08em;color:#f2a48f;font-weight:700}
.kh span{border:1px solid rgba(242,164,143,.6);border-radius:999px;padding:0 10px}
.kh time{color:#b9d0d1;font-weight:500;letter-spacing:.02em}
.kotoba figure{margin:0}
.kotoba blockquote{margin:0;font-family:"Shippori Mincho B1",serif;font-weight:800;font-size:16px;line-height:1.6;word-break:auto-phrase}
.kotoba figcaption{margin-top:2px;font-size:12px}
.kotoba figcaption #k-who{font-weight:700}
.kotoba figcaption #k-who::before{content:"— ";color:#f2a48f}
.kotoba figcaption #k-src{color:#b9d0d1;margin-left:6px}
.km{margin:4px 0 0;color:#b9d0d1;font-size:12px}
@media(max-width:640px){.kotoba{padding-left:18px}.kotoba::before{left:6px;font-size:72px}}
'''


def main():
    check()
    p = ROOT / "public/index.html"
    s = p.read_text()
    sec = section()
    s = re.sub(r"<!--KOTOBA-->.*?<!--/KOTOBA-->", lambda m: sec, s, flags=re.S)
    if "/* 今日のことば */" in s:
        a = s.index("/* 今日のことば */"); b = s.index("/* トピックス */")
        s = s[:a] + CSS + s[b:]
    else:
        b = s.index("/* トピックス */")
        s = s[:b] + CSS + s[b:]
    p.write_text(s)
    print("ok", len(KOTOBA), "件 / 最後の日付", KOTOBA[-1]["d"])


if __name__ == "__main__":
    main()
