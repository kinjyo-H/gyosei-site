# gyosei-site

Sanri行政書士事務所のホームページ（https://sanri-gyousei.com/）の元ファイル。

- `public/` の中身がそのまま公開される
- main ブランチに保存すると、Cloudflare（Worker: gyosei-site）が自動で取り込み、1〜2分で反映される

## 各ページの「最終更新」
- 取扱業務の各ページ（`public/<ページ名>/index.html` と `src/<ページ名>.body.html`）の冒頭に「最終更新 令和○年○月○日　根拠法令：…（e-Gov法令検索）」の行（`<p class="upd">`）がある。
- 本文の内容を変えたときは、この日付も書き換える（src と public の両方）。
