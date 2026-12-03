# 「今日のことば」のデータと生成スクリプト
# 使い方: python3 src/kotoba.py  → public/index.html の <!--KOTOBA-->〜<!--/KOTOBA--> を更新
# 出典がはっきりしたものだけを載せる（作者不明の「名言」や、本人の言葉か確かめられないものは載せない）。
# 日本時間の日付で毎日入れ替わる（KOTOBA の順に1日1つ）。
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# q=ことば, who=人物・書名, src=出典, m=意味（事務所の言葉で短く）
KOTOBA = [
    dict(q="大事をなさんと欲せば、小さなる事を怠らず勤むべし。小積もりて大となればなり。", who="二宮尊徳", src="『二宮翁夜話』",
         m="大きなことを成しとげたいなら、目の前の小さなことを怠らずに続ける。小さな積み重ねが、やがて大きな成果になります。"),
    dict(q="為せば成る　為さねば成らぬ　何事も　成らぬは人の　為さぬなりけり", who="上杉鷹山", src="（伝）",
         m="やろうとすれば道は開け、やらなければ何も始まらない。できないのは、やらないからだ、という教えです。"),
    dict(q="天の時は地の利に如かず。地の利は人の和に如かず。", who="孟子", src="『孟子』公孫丑下",
         m="よい時機も、よい土地の条件にはかなわない。よい土地の条件も、人と人との和にはかなわない。"),
    dict(q="備え有れば患い無し。", who="『書経』", src="説命中",
         m="前もって備えておけば、いざというときに心配がいらない。手続きも、早めの確認がいちばんの備えです。"),
    dict(q="あやまちは、やすき所になりて、必ず仕る事に候ふ。", who="吉田兼好", src="『徒然草』第109段",
         m="木登りの名人の言葉。失敗は難しい所ではなく、もう大丈夫と気がゆるんだ所で起こる、という戒めです。"),
    dict(q="道は邇しと雖も行かざれば至らず。事は小なりと雖も為さざれば成らず。", who="荀子", src="『荀子』修身",
         m="道が近くても、歩き出さなければ着かない。小さなことでも、手をつけなければ終わらない。"),
    dict(q="まくとぅそーけー　なんくるないさ", who="沖縄のことわざ", src="",
         m="誠を尽くしていれば、なんとかなる。「なんくるないさ」の前には、まず誠実に取り組むことがあります。"),
    dict(q="過ちて改めざる、是を過ちと謂う。", who="孔子", src="『論語』衛霊公",
         m="過ちをしても改めないこと、それこそが本当の過ちである。"),
    dict(q="千日の稽古を鍛とし、万日の稽古を錬とす。", who="宮本武蔵", src="『五輪書』水の巻",
         m="千日の稽古で鍛え、万日の稽古で練り上げる。技は長い積み重ねで磨かれます。"),
    dict(q="至誠にして動かざる者は、未だ之れ有らざるなり。", who="孟子", src="『孟子』離婁上",
         m="まごころを尽くして、心を動かされない人はいない。"),
    dict(q="千里の行も足下に始まる。", who="老子", src="『老子』第64章",
         m="千里の旅も、足もとの一歩から始まる。"),
    dict(q="いちゃりばちょーでー", who="沖縄のことわざ", src="",
         m="一度出会えば、みな兄弟。人とのご縁を大切にする沖縄の心です。"),
    dict(q="之を知る者は之を好む者に如かず。之を好む者は之を楽しむ者に如かず。", who="孔子", src="『論語』雍也",
         m="知っている人は好きな人にかなわない。好きな人は楽しんでいる人にかなわない。"),
    dict(q="初心の人、二つの矢を持つことなかれ。", who="吉田兼好", src="『徒然草』第92段",
         m="二本目の矢があると思うと、一本目に気がゆるむ。一回一回を、これきりと思って取り組む心がけです。"),
    dict(q="1オンスの予防は、1ポンドの治療に値する。", who="ベンジャミン・フランクリン", src="1735年（火災への備えについて）",
         m="わずかな予防は、たくさんの手当てに勝る。後から直すより、先に防ぐほうがずっと安く済みます。"),
    dict(q="速やかならんと欲すれば則ち達せず。小利を見れば則ち大事成らず。", who="孔子", src="『論語』子路",
         m="急ぎすぎると、かえって目的にたどり着けない。目先の小さな得にとらわれると、大きなことは成しとげられない。"),
    dict(q="天下の難事は必ず易きより作り、天下の大事は必ず細より作る。", who="老子", src="『老子』第63章",
         m="難しいことも、やさしいところから始まる。大きなことも、細かいところから始まる。"),
    dict(q="義を見て為さざるは、勇無きなり。", who="孔子", src="『論語』為政",
         m="なすべきことと分かっていながら行わないのは、勇気がないからである。"),
    dict(q="信の世界に偽詐多く、疑の世界に真理多し。", who="福沢諭吉", src="『学問のすゝめ』十五編",
         m="何でも信じこむところには偽りが多く、疑って確かめるところに真実が多い。確かめることの大切さを説いた言葉です。"),
    dict(q="其の身正しければ、令せずして行わる。", who="孔子", src="『論語』子路",
         m="自分の行いが正しければ、命令しなくても人は動く。"),
    dict(q="故きを温ねて新しきを知る。", who="孔子", src="『論語』為政",
         m="昔のことをよく学び、そこから新しい知恵を得る。"),
    dict(q="徳は孤ならず、必ず隣有り。", who="孔子", src="『論語』里仁",
         m="誠実に生きる人は孤立しない。必ず理解し、支えてくれる人が現れる。"),
    dict(q="過てば則ち改むるに憚ること勿れ。", who="孔子", src="『論語』学而",
         m="間違えたと気づいたら、ためらわずに改める。"),
]

e = html.escape


def section():
    k = KOTOBA[0]
    data = json.dumps([[x["q"], x["who"], x["src"], x["m"]] for x in KOTOBA], ensure_ascii=False)
    return f'''<!--KOTOBA-->
<section class="kotoba" aria-labelledby="h-kotoba">
  <div class="wrap">
    <p class="kh" id="h-kotoba"><span>今日のことば</span><time id="k-date"></time></p>
    <figure>
      <blockquote id="k-q">{e(k["q"])}</blockquote>
      <figcaption><span id="k-who">{e(k["who"])}</span><span id="k-src">{e(k["src"])}</span></figcaption>
      <p class="km" id="k-m">{e(k["m"])}</p>
    </figure>
  </div>
</section>
<script>
(()=>{{const K={data};
const now=new Date(Date.now()+9*3600e3);const day=Math.floor(now.getTime()/864e5);const k=K[((day%K.length)+K.length)%K.length];
const $=id=>document.getElementById(id);$('k-q').textContent=k[0];$('k-who').textContent=k[1];$('k-src').textContent=k[2];$('k-m').textContent=k[3];
$('k-date').textContent=(now.getUTCMonth()+1)+'月'+now.getUTCDate()+'日';}})();
</script>
<!--/KOTOBA-->'''


CSS = '''/* 今日のことば */
.kotoba{background:var(--sea2);color:#fff;padding:clamp(40px,6vw,72px) max(5vw,16px);position:relative;overflow:hidden}
.kotoba::before{content:"“";position:absolute;left:max(3vw,8px);top:-30px;font-family:"Shippori Mincho B1",serif;font-size:clamp(160px,22vw,260px);line-height:1;color:rgba(242,164,143,.18);pointer-events:none}
.kotoba .wrap{max-width:900px;position:relative}
.kh{display:flex;align-items:center;gap:14px;margin:0 0 18px;font-size:14px;letter-spacing:.12em;color:#f2a48f;font-weight:700}
.kh span{border:1px solid rgba(242,164,143,.6);border-radius:999px;padding:2px 14px}
.kh time{color:#b9d0d1;font-weight:500;letter-spacing:.04em}
.kotoba figure{margin:0}
.kotoba blockquote{margin:0;font-family:"Shippori Mincho B1",serif;font-weight:800;font-size:clamp(22px,3.2vw,34px);line-height:1.6;text-wrap:balance;word-break:auto-phrase}
.kotoba figcaption{margin-top:14px;display:flex;gap:12px;flex-wrap:wrap;align-items:baseline;font-size:15px}
.kotoba figcaption #k-who{font-weight:700}
.kotoba figcaption #k-who::before{content:"— ";color:#f2a48f}
.kotoba figcaption #k-src{color:#b9d0d1;font-size:14px}
.km{margin:16px 0 0;color:#d3e3e4;font-size:15px;max-width:44em;border-top:1px solid rgba(255,255,255,.18);padding-top:14px}
'''


def main():
    p = ROOT / "public/index.html"
    s = p.read_text()
    sec = section()
    if "<!--KOTOBA-->" in s:
        s = re.sub(r"<!--KOTOBA-->.*?<!--/KOTOBA-->", lambda m: sec, s, flags=re.S)
    else:
        k = s.index("<!--/TOPICS-->") + len("<!--/TOPICS-->")
        s = s[:k] + "\n" + sec + s[k:]
    if "/* 今日のことば */" in s:
        a = s.index("/* 今日のことば */"); b = s.index("/* トピックス */")
        s = s[:a] + CSS + s[b:]
    else:
        b = s.index("/* トピックス */")
        s = s[:b] + CSS + s[b:]
    p.write_text(s)
    print("ok", len(KOTOBA))


if __name__ == "__main__":
    main()
