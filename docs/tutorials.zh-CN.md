# 教程

[English](tutorials.md) · [繁體中文](tutorials.zh-TW.md) · **简体中文** · [日本語](tutorials.ja.md) · [한국어](tutorials.ko.md) · [Español](tutorials.es.md) · [Français](tutorials.fr.md) · [Deutsch](tutorials.de.md) · [Português (Brasil)](tutorials.pt-BR.md) · [Tiếng Việt](tutorials.vi.md)

[返回 README](README.zh-CN.md)

六个简短教程。请先完成第一个，之后顺序随意。“Kettle & Fog”是虚构的茶店，数字只是示范。

1. [设置你的品牌](#brand)
2. [把爆款变成自己的脚本](#research)
3. [把一段长录音变成一周帖子](#week)
4. [制作并检查短视频](#video)
5. [发布，然后从中学习](#publish)
6. [在 Meta Muse 使用](#muse)

<a id="brand"></a>
## 1. 设置你的品牌

**你需要：** 你的网站，或五到十条你满意的旧帖子。

1. 对助理说：“读我的网站，帮我写 design.md。网站是……”
2. 助理会从网站的代码读取颜色和字体，从你自己写的句子学习语气。
3. 它只会问找不到的事：写给谁看、最想让人记住什么、哪些宣传说法已获批准、哪些话绝对不说。
4. 看一遍，不对就改，然后确认。之后每一步都会遵守这个文件。

好规则是可以被违反的规则。“不可说‘排毒’”有用，“要亲切”没有用。

**你会得到：** `marketing/<brand>/design.md`。

<a id="research"></a>
## 2. 把爆款变成自己的脚本

大账号的一百万次播放可能只是平常日子。要找的是超过**自己账号**平时表现的帖子。

1. 每个账号收集约十条近期帖子，普通的也要，放进 `posts.csv`：

   ```csv
   account,url,views
   teashop,p5,980
   teashop,p6,4700
   teashop,p7,1000
   ```

2. 说：“找出 posts.csv 里的爆款，给我三个脚本。”以示范茶店的十条帖子为例，检查结果是：

   ```text
     4.5x       4,700 vs usual 1,035  teashop  p6
   ```

3. 助理会解释那条帖子大概为什么成功：第一句、承诺、先后次序。
4. 它会提出最多三个脚本，只借用结构，不抄字句。你选一个。

| 时间 | 说 | 从哪个字开始 | 画面文字 |
|---|---|---|---|
| 0-2 秒 | 你的绿茶被你烫坏了。 | 你的 | 茶烫坏了？ |
| 2-9 秒 | 滚水会让茶变苦。 | 滚水 | 太热会苦 |
| 9-16 秒 | 关火，等三分钟再泡。 | 关火 | 等 3 分钟 |
| 结尾 | 今晚试试看。 | 今晚 | 今晚试 |

**你会得到：** `content/<name>/script.md`。时间只记在这个表里，画面、字幕和声音才不会错位。

<a id="week"></a>
## 3. 把一段长录音变成一周帖子

**你需要：** 播客、演讲、直播或长视频，或者它的文字稿。

1. 说：“把这个变成一周的帖子。”
2. 助理会列出能独立成篇的片段和时间。
3. 每个片段只配**一种**最合适的形式：短视频、轮播图、串文或博客。只有三个够好，就做三件，不会硬凑十五件。
4. 每件都会按该平台的阅读习惯重写，再检查长度：

   ```text
   ok   threads.md [58]
   ok   x.md [58]
   ```

5. 整周安排写进 `calendar.md`，最强的先发。

用眼睛数很容易出错：在 X，一个中文字算两个字符，一条链接算 23 个。

<a id="video"></a>
## 4. 制作并检查短视频

三种做法：

- **你亲自拍摄。** 助理给你拍摄清单，再提出剪辑方案，等你同意。
- **助理用代码制作，** 最好配合 [HyperFrames](https://github.com/heygen-com/hyperframes)。
- **只有文字和图片。** 技能附有一个后备小工具，需要 `ffmpeg` 和 Python 包 Pillow。

[观看示范视频](https://ketherchau.github.io/marketing-pipeline-skill/watch/zh-CN.html#backup)（11 秒，无声）。它由后备工具制作，内容只有四行：

```python
SHOTS = [                         # 秒数、标题、小字、图片或 None
    (2.5, "You're burning your green tea", "", None),
    (3.0, "Boiling water turns it bitter", "", None),
    (3.0, "Kettle off. Wait 3 minutes.", "Then pour", None),
    (2.5, "Try it tonight", "Kettle & Fog", None),
]
```

之后每个视频都要通过同一个检查：

```text
ok   final.mp4 1080x1920 30/1 fps 11.00s
     note: no sound track
     look at sheet.jpg, left to right: 0.5s, 1.9s, 3.4s, 4.8s, 6.2s, 7.6s, 9.1s, 10.5s
```

<img src="images/video-check.jpg" alt="示范视频的八帧画面合成一张图" width="620">

时长不对、声音和画面长度不符、无声或爆音，都不会通过。那张合成图用来判断数字看不到的事：开场看得清吗？字幕清楚吗？像你的品牌吗？助理听不到声音，请你亲自听一次。

<a id="publish"></a>
## 5. 发布，然后从中学习

<img src="images/approval.png" alt="对话中，助理展示完成的帖子并等待同意" width="620">

1. 说：“准备好那条茶的帖子。”你会看到完整文字、媒体、账号、时间和 AI 标签。
2. 同意，或要求修改。只要有任何改动，它会再问你一次。
3. 自己动手发布，或使用你已设置好的官方连接。技能绝不会替你在 Facebook、Instagram 或 Threads 上自动点击，因为账号会因此受限。
4. 大约两天后，以及一周后，说：“这是数据。”
5. 助理会把每条帖子与**你自己**的平时表现比较，在 `playbook.md` 写一行，并建议下次改一件事。

如果某个题材做得好却一直没人看，先换题材，再改剪辑。

<a id="muse"></a>
## 6. 在 Meta Muse 使用

> Muse 指南是新的，尚未在 Muse 内测试。如有问题，请[提出 issue](https://github.com/ketherchau/marketing-pipeline-skill/issues)。

Muse 没有安装技能的按钮，所以要在对话中交给它。

1. 填上你的品牌，把这段发给 Muse：

   ```text
   阅读 https://github.com/ketherchau/marketing-pipeline-skill，包括 skills/marketing-pipeline/SKILL.md 和 references/muse.md。把 skills/marketing-pipeline 文件夹保存成名为 marketing-pipeline 的工作区技能。然后为我的品牌 [名称和网站] 完成设置，并创建它描述的营销 Space。不要发布任何内容。
   ```

   如果 Muse 打不开链接，请[下载 zip](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) 再附加到对话。

2. 打开 Space，加入一个点子，关闭后再打开，确认已保存。
3. 之后在任何对话说“用我的 marketing-pipeline 技能”就可以。

<img src="images/space.png" alt="两个手机画面：今日清单，以及一条帖子的文字、长度和按钮" width="620">

这张图是技能交给 Muse 的设计草图，你的 Space 会有所不同。

- “Mark ready”只表示草稿可以，不会发布任何东西。
- 想给别人看 Space，请私下邀请。公开链接会连未发布的帖子一并复制出去。

完整指南见 [muse.md](../skills/marketing-pipeline/references/muse.md)（英文）。
