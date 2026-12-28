# チュートリアル

[English](tutorials.md) · [繁體中文](tutorials.zh-TW.md) · [简体中文](tutorials.zh-CN.md) · **日本語** · [한국어](tutorials.ko.md) · [Español](tutorials.es.md) · [Français](tutorials.fr.md) · [Deutsch](tutorials.de.md) · [Português (Brasil)](tutorials.pt-BR.md) · [Tiếng Việt](tutorials.vi.md)

[README に戻る](README.ja.md)

短いチュートリアルが六つあります。最初に 1 を済ませれば、残りはどの順番でもかまいません。「Kettle & Fog」は架空のお茶屋で、数字は見本です。

1. [ブランドを設定する](#brand)
2. [伸びた投稿から自分の台本を作る](#research)
3. [長い録音を一週間分の投稿にする](#week)
4. [短い動画を作って確認する](#video)
5. [公開して、結果から学ぶ](#publish)
6. [Meta Muse で使う](#muse)

<a id="brand"></a>
## 1. ブランドを設定する

**用意するもの：** あなたのサイト、または気に入っている過去の投稿を五〜十件。

1. 「サイトを読んで design.md を書いて。サイトは……」と伝えます。
2. アシスタントは色とフォントをサイトのコードから、口調をあなた自身の文章から読み取ります。
3. 見つからないことだけを質問します。誰に向けたものか、一つだけ覚えてほしいことは何か、使ってよい表現はどれか、絶対に言いたくないことは何か。
4. 結果を読み、違うと思うところを直してから承認します。以降の段階はすべてこのファイルに従います。

役に立つのは、破ったかどうかがわかるルールです。「『デトックス』と言わない」は使えますが、「親しみやすく」は使えません。

**得られるもの：** `marketing/<brand>/design.md`

<a id="research"></a>
## 2. 伸びた投稿から自分の台本を作る

大きなアカウントの百万再生は、いつもどおりの数字かもしれません。探すのは、**そのアカウント自身の**普段を超えた投稿です。

1. アカウントごとに最近の投稿を十件ほど、普通のものも含めて集め、`posts.csv` に入れます。

   ```csv
   account,url,views
   teashop,p5,980
   teashop,p6,4700
   teashop,p7,1000
   ```

2. 「posts.csv から伸びた投稿を見つけて、台本を三つ作って」と伝えます。見本のお茶屋の十件では、次のように表示されます。

   ```text
     4.5x       4,700 vs usual 1,035  teashop  p6
   ```

3. アシスタントが、その投稿が伸びたと思われる理由を説明します。最初の一行、約束している内容、話の順番です。
4. 言葉ではなく型だけを借りた台本を、最大三つ提案します。一つ選んでください。

| 時間 | 話すこと | 始まりの言葉 | 画面の文字 |
|---|---|---|---|
| 0-2 秒 | その緑茶、熱すぎます。 | その | お茶、熱すぎ？ |
| 2-9 秒 | 熱湯だと苦くなります。 | 熱湯 | 熱すぎ = 苦い |
| 9-16 秒 | 火を止めて三分待ってから注ぎます。 | 火を | 3 分待つ |
| 最後 | 今夜試してみて。 | 今夜 | 今夜 |

**得られるもの：** `content/<name>/script.md`。時間はこの表だけに書くので、映像、字幕、音がずれません。

<a id="week"></a>
## 3. 長い録音を一週間分の投稿にする

**用意するもの：** ポッドキャスト、講演、ライブ配信、長い動画、またはその文字起こし。

1. 「これを一週間分の投稿にして」と伝えます。
2. アシスタントが、それだけで意味が通る場面を時刻付きで一覧にします。
3. 場面ごとに最適な形式を**一つだけ**選びます。短い動画、カルーセル、スレッド、ブログ記事などです。強い場面が三つなら、作るのは三本です。十五本に水増ししません。
4. それぞれを、その場所での読まれ方に合わせて書き直し、長さを確認します。

   ```text
   ok   threads.md [58]
   ok   x.md [58]
   ```

5. 一週間の予定を、強いものから順に `calendar.md` に書きます。

目で数えると間違えます。X では日本語の文字は二つ分、リンクは 23 文字分です。

<a id="video"></a>
## 4. 短い動画を作って確認する

方法は三つあります。

- **自分で撮る。** アシスタントが撮影リストを渡し、編集案を出して承認を待ちます。
- **アシスタントがコードで作る。** [HyperFrames](https://github.com/heygen-com/hyperframes) との組み合わせが最適です。
- **文字と画像だけ。** スキルに小さな予備ツールが入っています。`ffmpeg` と Python パッケージの Pillow が必要です。

[見本動画を見る](https://ketherchau.github.io/marketing-pipeline-skill/watch/ja.html#backup)（11 秒、音なし）。予備ツールに次の四行を渡して作りました。

```python
SHOTS = [                         # 秒数、見出し、小さい行、画像または None
    (2.5, "You're burning your green tea", "", None),
    (3.0, "Boiling water turns it bitter", "", None),
    (3.0, "Kettle off. Wait 3 minutes.", "Then pour", None),
    (2.5, "Try it tonight", "Kettle & Fog", None),
]
```

どの動画も、最後に同じ確認を通ります。

```text
ok   final.mp4 1080x1920 30/1 fps 11.00s
     note: no sound track
     look at sheet.jpg, left to right: 0.5s, 1.9s, 3.4s, 4.8s, 6.2s, 7.6s, 9.1s, 10.5s
```

<img src="images/video-check.jpg" alt="見本動画の八コマを一枚にまとめた画像" width="620">

長さの間違い、映像と合わない音の長さ、無音や音割れがあると不合格になります。一枚の画像は、数字ではわからないことを判断するためのものです。冒頭は読めるか、字幕は見やすいか、あなたのブランドらしいか。アシスタントは音を聞けないので、一度ご自身で聞いてください。

<a id="publish"></a>
## 5. 公開して、結果から学ぶ

<img src="images/approval.png" alt="完成した投稿を見せて承認を待つアシスタントとのチャット" width="620">

1. 「お茶の投稿を準備して」と伝えます。文章、メディア、アカウント、時刻、AI ラベルがそのまま表示されます。
2. 承認するか、変更を頼みます。何かが変われば、もう一度確認されます。
3. 手動か、設定済みの公式の連携で公開します。スキルが Facebook、Instagram、Threads を代わりにクリック操作することはありません。アカウントが制限される原因になるためです。
4. 約二日後と一週間後に「数字はこうです」と伝えます。
5. アシスタントが投稿ごとに**あなた自身の**普段と比べ、`playbook.md` に一行書き、次に変えることを一つ提案します。

よくできた投稿なのに同じ題材で伸びない状態が続くなら、編集より先に題材を変えてください。

<a id="muse"></a>
## 6. Meta Muse で使う

> Muse 用ガイドは新しく、まだ Muse 内で検証していません。うまくいかないときは [issue を立ててください](https://github.com/ketherchau/marketing-pipeline-skill/issues)。

Muse にはスキルのインストールボタンがないので、チャットで渡します。

1. ブランドを書き入れて、これを Muse に送ります。

   ```text
   https://github.com/ketherchau/marketing-pipeline-skill を、skills/marketing-pipeline/SKILL.md と references/muse.md も含めて読んで。skills/marketing-pipeline フォルダを marketing-pipeline という名前のワークスペーススキルとして保存して。次に、私のブランド [名前とサイト] 用に設定し、そこに書かれているマーケティング用 Space を作って。何も公開しないで。
   ```

   Muse がリンクを開けない場合は、[zip をダウンロード](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip)して添付してください。

2. Space を開きます。アイデアを一つ追加し、閉じてからもう一度開いて、保存されたか確かめます。
3. それ以降は、どのチャットでも「marketing-pipeline スキルを使って」と言えば使えます。

<img src="images/space.png" alt="スマホ画面二つ：今日のリストと、文章、長さ、ボタンのある投稿画面" width="620">

この画像は、スキルが Muse に渡す設計のイメージです。実際の見た目は異なります。

- 「Mark ready」は下書きに問題がないという意味で、何も公開しません。
- Space を誰かに見せるときは、個別に招待してください。公開リンクでは、未公開の投稿まで一緒にコピーされます。

詳しいガイドは [muse.md](../skills/marketing-pipeline/references/muse.md)（英語）にあります。
