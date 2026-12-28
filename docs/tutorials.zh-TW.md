# 教學

[English](tutorials.md) · **繁體中文** · [简体中文](tutorials.zh-CN.md) · [日本語](tutorials.ja.md) · [한국어](tutorials.ko.md) · [Español](tutorials.es.md) · [Français](tutorials.fr.md) · [Deutsch](tutorials.de.md) · [Português (Brasil)](tutorials.pt-BR.md) · [Tiếng Việt](tutorials.vi.md)

[返回 README](README.zh-TW.md)

六個簡短教學。請先完成第一個，之後次序隨意。「Kettle & Fog」是虛構的茶店，數字只是示範。

1. [設定你的品牌](#brand)
2. [把爆款變成自己的腳本](#research)
3. [把一段長錄音變成一週貼文](#week)
4. [製作並檢查短片](#video)
5. [發佈，然後從中學習](#publish)
6. [在 Meta Muse 使用](#muse)

<a id="brand"></a>
## 1. 設定你的品牌

**你需要：** 你的網站，或五至十則你滿意的舊貼文。

1. 對助理說：「讀我的網站，幫我寫 design.md。網站是……」
2. 助理會從網站的程式碼讀取顏色和字型，從你自己寫的句子學習語氣。
3. 它只會問找不到的事：寫給誰看、最想人記住什麼、哪些宣稱已獲批准、哪些話絕對不說。
4. 看一遍，不對就改，然後確認。之後每一步都會遵守這個檔案。

好規則是可以被違反的規則。「不可說『排毒』」有用，「要親切」沒有用。

**你會得到：** `marketing/<brand>/design.md`。

<a id="research"></a>
## 2. 把爆款變成自己的腳本

大帳號的一百萬次觀看可能只是平常日子。要找的是超越**自己帳號**平常表現的貼文。

1. 每個帳號收集約十則近期貼文，普通的也要，放進 `posts.csv`：

   ```csv
   account,url,views
   teashop,p5,980
   teashop,p6,4700
   teashop,p7,1000
   ```

2. 說：「找出 posts.csv 裡的爆款，給我三個腳本。」以示範茶店的十則貼文為例，檢查結果是：

   ```text
     4.5x       4,700 vs usual 1,035  teashop  p6
   ```

3. 助理會解釋那則貼文大概為何成功：第一句、承諾、先後次序。
4. 它會提出最多三個腳本，只借用結構，不抄字句。你選一個。

| 時間 | 說 | 從哪個字開始 | 畫面文字 |
|---|---|---|---|
| 0-2 秒 | 你的綠茶被你燙壞了。 | 你的 | 茶燙壞了？ |
| 2-9 秒 | 滾水會令茶變苦。 | 滾水 | 太熱會苦 |
| 9-16 秒 | 關火，等三分鐘才沖。 | 關火 | 等 3 分鐘 |
| 結尾 | 今晚試試看。 | 今晚 | 今晚試 |

**你會得到：** `content/<name>/script.md`。時間只記在這個表，畫面、字幕和聲音才不會走散。

<a id="week"></a>
## 3. 把一段長錄音變成一週貼文

**你需要：** 播客、演講、直播或長片，或者它的逐字稿。

1. 說：「把這個變成一週的貼文。」
2. 助理會列出能獨立成篇的片段和時間。
3. 每個片段只配**一種**最合適的形式：短片、輪播圖、串文或網誌。只有三個夠好，就做三件，不會硬湊十五件。
4. 每件都會按該平台的閱讀習慣重寫，再檢查長度：

   ```text
   ok   threads.md [58]
   ok   x.md [58]
   ```

5. 整週安排寫進 `calendar.md`，最強的先發。

用眼睛數很容易出錯：在 X，一個中文字算兩個字元，一條連結算 23 個。

<a id="video"></a>
## 4. 製作並檢查短片

三種做法：

- **你親自拍攝。** 助理給你拍攝清單，再提出剪接方案，等你同意。
- **助理用程式碼製作，** 最好配合 [HyperFrames](https://github.com/heygen-com/hyperframes)。
- **只有文字和圖片。** 技能附有一個後備小工具，需要 `ffmpeg` 和 Python 套件 Pillow。

[觀看示範短片](https://ketherchau.github.io/marketing-pipeline-skill/watch/zh-TW.html#backup)（11 秒，無聲）。它由後備工具製作，內容只有四行：

```python
SHOTS = [                         # 秒數、標題、小字、圖片或 None
    (2.5, "You're burning your green tea", "", None),
    (3.0, "Boiling water turns it bitter", "", None),
    (3.0, "Kettle off. Wait 3 minutes.", "Then pour", None),
    (2.5, "Try it tonight", "Kettle & Fog", None),
]
```

之後每條片都要通過同一個檢查：

```text
ok   final.mp4 1080x1920 30/1 fps 11.00s
     note: no sound track
     look at sheet.jpg, left to right: 0.5s, 1.9s, 3.4s, 4.8s, 6.2s, 7.6s, 9.1s, 10.5s
```

<img src="images/video-check.jpg" alt="示範短片的八格畫面合成一張圖" width="620">

片長不對、聲音和畫面長度不符、無聲或爆音，都不會通過。那張合成圖用來判斷數字看不到的事：開場看得清嗎？字幕清楚嗎？像你的品牌嗎？助理聽不到聲音，請你親自聽一次。

<a id="publish"></a>
## 5. 發佈，然後從中學習

<img src="images/approval.png" alt="對話中，助理展示完成的貼文並等待同意" width="620">

1. 說：「準備好那則茶的貼文。」你會看到完整文字、媒體、帳號、時間和 AI 標籤。
2. 同意，或要求修改。只要有任何改動，它會再問你一次。
3. 自己動手發佈，或使用你已設定好的官方連接。技能絕不會替你在 Facebook、Instagram 或 Threads 上自動點按，因為帳號會因此受限。
4. 大約兩天後，以及一週後，說：「這是數據。」
5. 助理會把每則貼文與**你自己**的平常表現比較，在 `playbook.md` 寫一行，並建議下次改一件事。

如果某個題材做得好卻一直沒人看，先換題材，再改剪接。

<a id="muse"></a>
## 6. 在 Meta Muse 使用

> Muse 指南是新的，尚未在 Muse 內測試。如有問題，請[提出 issue](https://github.com/ketherchau/marketing-pipeline-skill/issues)。

Muse 沒有安裝技能的按鈕，所以要在對話中交給它。

1. 填上你的品牌，把這段傳給 Muse：

   ```text
   閱讀 https://github.com/ketherchau/marketing-pipeline-skill，包括 skills/marketing-pipeline/SKILL.md 和 references/muse.md。把 skills/marketing-pipeline 資料夾存成名為 marketing-pipeline 的工作區技能。然後為我的品牌 [名稱和網站] 完成設定，並建立它描述的行銷 Space。不要發佈任何內容。
   ```

   如果 Muse 打不開連結，請[下載 zip](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) 再附加到對話。

2. 打開 Space，加入一個點子，關閉後再打開，確認有儲存。
3. 之後在任何對話說「用我的 marketing-pipeline 技能」就可以。

<img src="images/space.png" alt="兩個手機畫面：今日清單，以及一則貼文的文字、長度和按鈕" width="620">

這張圖是技能交給 Muse 的設計草圖，你的 Space 會有所不同。

- 「Mark ready」只表示草稿可以，不會發佈任何東西。
- 想給別人看 Space，請私下邀請。公開連結會連未發佈的貼文一併複製出去。

完整指南見 [muse.md](../skills/marketing-pipeline/references/muse.md)（英文）。
