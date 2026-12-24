// 閲覧数カウンター（sanri-gyousei.com）
// 各ページの末尾のスクリプトが /_v にページのパスを送り、日付（日本時間）とパスごとの件数を D1（sanri-views）に記録する。
// クッキー・IPアドレスなどの個人の情報は記録しない。ページ本体は今までどおり public/ の静的ファイルを返す。
const BOT = /bot|crawl|spider|slurp|headless|lighthouse|preview|facebookexternalhit|embedly/i;
const KNOWN = new Set(["/", "/topics/", "/nouchi-tenyou/", "/noushin-jogai/", "/saiene-shuchi/", "/kaihatsu-kyoka/", "/morido-kisei/", "/taiyoukou-meigi/", "/bochi-kyoka/", "/shukyo-hojin/", "/keieiryoku-kojo/", "/404"]);

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    // www 付き（https://www.sanri-gyousei.com/…）で来たら、www なしの https へ 301 で転送する
    if (url.hostname.startsWith("www.")) {
      url.hostname = url.hostname.slice(4);
      url.protocol = "https:";
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname === "/_v") {
      if (request.method === "POST" && env.VIEWS) {
        try {
          const ua = request.headers.get("user-agent") || "";
          let path = (await request.text()).slice(0, 100);
          if (!KNOWN.has(path) && !/^\/topics\/[a-z0-9-]{1,60}\/$/.test(path)) path = "(その他)";
          if (!BOT.test(ua)) {
            const day = new Date(Date.now() + 9 * 3600 * 1000).toISOString().slice(0, 10);
            await env.VIEWS.prepare(
              "INSERT INTO views (day, path, n) VALUES (?1, ?2, 1) ON CONFLICT(day, path) DO UPDATE SET n = n + 1"
            ).bind(day, path).run();
          }
        } catch (e) { /* 記録に失敗しても閲覧者には影響させない */ }
      }
      return new Response(null, { status: 204, headers: { "cache-control": "no-store" } });
    }
    return env.ASSETS.fetch(request);
  },
};
