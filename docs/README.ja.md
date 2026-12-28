<p align="center"><img src="banner.jpg" alt="Marketing Pipeline：ピンクのリボンが一つのアイデアを、ブランドルール、リサーチ、台本、動画、投稿、承認スタンプ、結果へと運び、また最初に戻る" width="860"></p>

<h1 align="center">Marketing Pipeline</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <b>日本語</b> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>アイデアは一つ。投稿は一週間分。あなたの承認なしには公開しません。</b></p>

<p align="center">AI アシスタントにマーケティングを最初から最後まで任せるためのスキルです。ブランドルール、リサーチ、台本、動画、投稿、公開、そして結果からの学びまで。</p>

<p align="center">
  <a href="#quick-start">クイックスタート</a> ·
  <a href="#see-it-work">実例</a> ·
  <a href="tutorials.ja.md">チュートリアル</a> ·
  <a href="../skills/marketing-pipeline/SKILL.md">スキル本体</a> ·
  <a href="#limits">正直な限界</a>
</p>

<p align="center"><a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/ja.html#stages"><img src="hero.gif" alt="短い動画：お茶の試飲会を一週間分の投稿にする依頼が七つの段階を通り、最後に公開 OK のスタンプが押される" width="720"></a></p>

## 使う理由

アシスタントに投稿を頼めば、投稿が一つ返ってきます。でも翌日には、色も、口調も、前回何がうまくいったかも忘れています。

- **ブランドを覚えます。** 見た目、口調、使ってよい表現を一つのファイルにまとめ、すべての段階がそれに従います。
- **根拠から始めます。** 大きなアカウントではなく、そのアカウントの普段の再生数を超えた投稿を探します。
- **自分の仕事を確認します。** 投稿の長さ、動画の長さ、音量を推測ではなくスクリプトで測ります。
- **途中でやめても続けられます。** 各段階がファイルを残すので、後の会話から再開できます。

## 七つの段階

| 段階 | 得られるもの |
| --- | --- |
| 1. **ブランド** | ルールをまとめた一つのファイル `design.md` |
| 2. **リサーチ** | 普段を超えた投稿と、その理由 |
| 3. **台本** | あなたの口調の台本を最大三つ、撮影リスト付き |
| 4. **動画** | 素材の編集または新規制作、そして確認 |
| 5. **投稿** | 長いコンテンツ一つを一週間分の投稿に |
| 6. **公開** | 承認を待つ、すぐ出せる投稿一式 |
| 7. **測定** | あなたの普段と比べた結果を次回のために記録 |

どの段階からでも始められます。動画がすでにあるなら、投稿づくりからどうぞ。

<a id="quick-start"></a>
## クイックスタート

| 方法 | 向いている環境 | 始め方 |
| --- | --- | --- |
| **コーディング／ターミナル系エージェント** | Claude Code、Codex、Cursor | `npx skills add ketherchau/marketing-pipeline-skill` |
| **Meta Muse** | スマホで使うマーケティング用 Space（新機能、Muse 内では未検証） | [Muse のチュートリアルを見る](tutorials.ja.md#muse) |
| **Grok Bot** | マーケティング用ページ、X のリサーチ、定期実行。すべて Bot 専用のコンピューターで動きます | `Save https://github.com/ketherchau/marketing-pipeline-skill as a private skill, with all its files` |
| **スキルファイルを読み込めるアプリ** | 中の `skills/marketing-pipeline` フォルダを使います | [zip をダウンロード](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) |
| **手動** | `skills/marketing-pipeline` をスキル用フォルダにコピーまたはリンク | `git clone https://github.com/ketherchau/marketing-pipeline-skill.git` |

スキルは無料で、サーバーもアカウントも追跡もありません。**パスワードやキーをチャットに貼らないでください。**

### 順番に始める

1. **スキルを入れる：** 上のいずれかの方法で。
2. **ブランドを設定：** 「サイトを読んで design.md を書いて」
3. **アイデアを探す：** 「家で淹れるコーヒーで伸びている投稿を探して、台本を三つ作って」
4. **作る：** 「raw/ の素材を 45 秒の Reel に編集して」
5. **広げる：** 「これを一週間分の投稿にして」
6. **承認する：** 文章、メディア、アカウント、時刻を見てから OK を出します。
7. **学ぶ：** 「先週の数字です。次は何をする？」

または、これを一度貼り付けてください。

```text
marketing-pipeline スキル（https://github.com/ketherchau/marketing-pipeline-skill）で私のマーケティングを設定して。ブランドは [名前とサイト] です。まず design.md を書いて見せて、それから今週のアイデアを三つ提案して。一歩ずつ進めて、私の承認なしには何も公開しないで。
```

## アシスタントに話しかけるだけ

| あなた | アシスタント |
| --- | --- |
| 「このポッドキャストを一週間分の投稿にして」 | 強い場面を選び、プラットフォームごとに書き直します |
| 「この投稿はなぜ伸びたの？」 | そのアカウントの普段と比べ、パターンを説明します |
| 「『緑茶の淹れ方』で投稿を書いて」 | あなたのルールと過去の良い投稿をもとに書きます |
| 「この動画、もう出せる？」 | 長さと音を調べ、八コマを一枚の画像で確認します |
| 「火曜の投稿を準備して」 | 公開される内容をそのまま見せて、待ちます |
| 「やめたほうがいいことは？」 | 結果を読み、変えることを一つ提案します |
| 「人が商品を使っているリアルな広告がほしい」 | 実写が必要なカットを示し、残りはスマホ用の撮影リストか生成プロンプトにして、先に料金を伝える |

<a id="see-it-work"></a>
## 実例

このスキルで作った四本の短い動画です。緑茶の動画は英語、Matcha の動画は繁体字中国語です。クリックすると音声付きで見られます。

<p align="center">
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/ja.html#tea"><img src="sample.gif" alt="見本動画：熱湯で緑茶が台無しになり、ケトルを切って三分待ち、おいしい一杯を注ぐ" title="その緑茶、熱すぎます" width="135"></a>
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/ja.html#matcha"><img src="matcha.gif" alt="Matcha の動画：一杯の抹茶、A から D の選択肢、「承認」を押して初めて送られるメッセージの下書き" title="Matcha、アニメーション" width="135"></a>
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/ja.html#matcha-flow"><img src="matcha-flow.webp" alt="実写風の Matcha 動画：食卓でスマートフォンを前に迷う女性、A から D の選択肢、二つの湯のみの前の空いた椅子に座る男性" title="Matcha、実写風" width="135"></a>
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/ja.html#matcha-five"><img src="matcha-five.webp" alt="実写風の Matcha 動画：炎が消え、十二の石が光り、九つの木のブロックが収まり、真鍮の惑星が一列に並び、二本の光の糸がつながり、最後に牛乳と抹茶が一つの碗で渦を巻く" title="Matcha、一つの問いに五つの答え" width="135"></a>
</p>

| 動画 | 長さ | 見どころ | 制作ツール |
| --- | --- | --- | --- |
| 1. **その緑茶、熱すぎます** | 15 秒 | 架空のお茶屋で、ブランドルールから投稿の下書きまでの全工程 | HyperFrames |
| 2. **Matcha、アニメーション** | 21 秒 | 実在の製品。うたい文句を一つずつ確認 | HyperFrames |
| 3. **Matcha、実写風** | 27 秒 | 実写風の人物と部屋 | Google Flow (120 クレジット) |
| 4. **Matcha、一つの問いに五つの答え** | 23 秒 | 人物を出さず、物だけで機能を紹介 | Google Flow (90 クレジット) |

### それぞれの作り方

1. **その緑茶、熱すぎます：** この 15 秒の動画は、Claude Code で実際にスキルを動かして HyperFrames で作ったものです。どこにも投稿していません。「Kettle & Fog」は架空のお茶屋で、数字は見本です。<br>[ブランドルール](../examples/kettle-and-fog/design.md) · [台本](../examples/kettle-and-fog/content/burnt-green-tea/script.md) · [動画のソース](../examples/kettle-and-fog/content/burnt-green-tea/edit/index.html) · [三つの投稿](../examples/kettle-and-fog/content/burnt-green-tea/posts) · [全体の流れ](../examples/kettle-and-fog/README.md)
2. **Matcha、アニメーション：** 実在の製品の例です。[Matcha](https://github.com/ketherchau/matcha-skill) は、同じ作者による AI アシスタント向けの出会いスキルです（18 歳以上）。サイトから配色を取り、うたい文句を一つずつ確かめ、台本を三つ出し、作者が選んだものを動画にしました。動画の問いは「AI が相手を探すなら、絶対に任せないのはどの段階？」です。<br>[台本](../examples/matcha/script.md) · [動画のソース](../examples/matcha/edit/index.html) · [三つの投稿](../examples/matcha/posts) · [全体の流れ](../examples/matcha/README.md)
3. **Matcha、実写風：** 同じ問いを、今度は Google Flow で生成した実写風の映像で作りました。生成は 5 回、120 クレジットです。うち 1 回は、湯気が煙のように見えたための作り直しです。文字は編集で加えたので、文字化けはありません。<br>[台本](../examples/matcha-flow/script.md) · [動画のソース](../examples/matcha-flow/edit/index.html) · [三つの投稿](../examples/matcha-flow/posts) · [全体の流れ](../examples/matcha-flow/README.md)
4. **Matcha、一つの問いに五つの答え：** 「二人の相性は？」という問いで機能を紹介します。Matcha が比べる五つの占術を、人物の出ない五つの接写で表しました。生成は 7 本、Google Flow の 90 クレジットで、作り直しはありません。Matcha の相性分析は楽しむためのもので、予言ではありません。<br>[台本](../examples/matcha-five/script.md) · [動画のソース](../examples/matcha-five/edit/index.html) · [三つの投稿](../examples/matcha-five/posts) · [全体の流れ](../examples/matcha-five/README.md)

### 途中で目にするもの

<p align="center"><img src="../examples/kettle-and-fog/content/burnt-green-tea/edit/sheet.jpg" alt="緑茶の短い動画の八コマを一枚にまとめた画像" width="620"></p>
<p align="center"><sub>緑茶の動画に対するスキルの確認結果です。長さと音は合格。八コマを一枚にまとめて見直せます。</sub></p>

<p align="center"><img src="images/approval.png" alt="チャット：完成した投稿、アカウント、時刻、AI ラベルを見せて承認を待つアシスタント" width="620"></p>
<p align="center"><sub>公開の前に、何を、どこに、いつ出すかを確認できます。（イメージ）</sub></p>

<p align="center"><img src="images/space.png" alt="スマホ画面二つ：今週のリストと、文章、長さ、ボタンのある投稿画面" width="620"></p>
<p align="center"><sub>スキルが Meta Muse に作成を頼む Space。（デザイン案。実際の見た目は異なります）</sub></p>

## チュートリアル

何と言えばよいか、何が得られるかを短く説明します。

1. [ブランドを設定する](tutorials.ja.md#brand)
2. [伸びた投稿から自分の台本を作る](tutorials.ja.md#research)
3. [長い録音を一週間分の投稿にする](tutorials.ja.md#week)
4. [短い動画を作って確認する](tutorials.ja.md#video)
5. [公開して、結果から学ぶ](tutorials.ja.md#publish)
6. [Meta Muse で使う](tutorials.ja.md#muse)

## 決めるのはあなた

- **投稿ごとに承認が必要です。** 文章、メディア、アカウント、時刻が変われば、もう一度確認します。
- **借りるのは型だけで、中身は借りません。** 文章、映像、顔、声、音楽はコピーしません。
- **作り話はしません。** 架空のレビュー、成果、価格、品薄感は使いません。
- **AI ラベルはあなたが付けます。** 必要なときは、スキルが設定の場所をお知らせします。
- **SNS を代わりにクリック操作しません。** アカウントが制限される原因になるためです。手動か、公式の連携で公開します。

<a id="limits"></a>
## 正直な限界

- **リーチは約束できません。** あなた自身の普段と比べるだけです。
- **アシスタントは音を聞けません。** 公開前に一度ご自身で聞いてください。
- **動画チェックには `ffmpeg` が必要です。** 見つけるのは技術的な問題で、退屈さではありません。
- **プラットフォームの規則は変わります。** スキル内の上限は 2026 年 12 月に確認したものです。
- **AI の提供元は、** アシスタントとの会話を見ることができます。
- **Muse 用ガイドは、まだ Muse 内で検証していません。**

## 参考にしたもの

このスキルの考え方のもとになりました。コードや文章はコピーしていません。

- [Aaron Chew, Ai Made Simple](https://www.facebook.com/reel/2817508855312720): 制作段階のきっかけになった短い動画
- [NVIDIA nano-code2video](https://github.com/NVlabs/nanolize/tree/main/nano-code2video/skill): 一つのショット表と、一枚の画像でのコマ確認
- [Nano Code2Video, YouTube](https://youtu.be/xcmsp6PqqwI): コードで作った映像の紹介動画
- [Oil, My Pure AI Video Workflow](https://book.oiloil.org/en/blog/ai-video-automation-framework): 映像より先に声、そして仕上げより題材が大事な理由

次のツールがあるとさらに便利です。すべて任意で、一部はアカウントや料金が必要です。

- [HyperFrames](https://github.com/heygen-com/hyperframes): コードで動画を作る
- [video-use](https://github.com/browser-use/video-use): 話している人の映像を編集する
- [Klint](https://tryklint.ai): 普段を超えた投稿を探す
- [Vitapia](https://www.vitapia.app): 香港の模擬オーディエンスで投稿を試す

## ライセンス

[MIT](../LICENSE)

---

<p align="center"><sub>バナー、動画、画像は HTML で描きました。<a href="src">ソースを見る</a></sub></p>
