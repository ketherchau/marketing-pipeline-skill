<p align="center"><img src="banner.jpg" alt="Marketing Pipeline：一条粉色丝带带着一个点子，经过品牌规则、研究、脚本、视频、帖子、批准印章和效果，再回到起点" width="860"></p>

<h1 align="center">Marketing Pipeline</h1>

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README.zh-TW.md">繁體中文</a> ·
  <b>简体中文</b> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt-BR.md">Português (Brasil)</a> ·
  <a href="README.vi.md">Tiếng Việt</a>
</p>

<p align="center"><b>一个点子进去，一周帖子出来。没有你同意，绝不发布。</b></p>

<p align="center">这个技能教你的 AI 助理从头到尾做好营销：品牌规则、研究、脚本、视频、帖子、发布，以及从结果中学习。</p>

<p align="center">
  <a href="#quick-start">快速开始</a> ·
  <a href="#see-it-work">实际效果</a> ·
  <a href="tutorials.zh-CN.md">教程</a> ·
  <a href="../skills/marketing-pipeline/SKILL.md">技能文件</a> ·
  <a href="#limits">坦白说限制</a>
</p>

<p align="center"><a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/zh-CN.html#stages"><img src="hero.gif" alt="短片：把品茶会变成一周帖子的请求走过七个阶段，最后盖上可以发布的印章" width="720"></a></p>

## 为什么用它？

让助理写一条帖子，你会得到一条帖子。明天再问，它已经忘了你的颜色、语气，以及上次什么有效。

- **记得你的品牌。** 一个文件记下外观、语气和已批准的宣传说法，每一步都照着做。
- **从证据出发。** 它找的是超过自己账号平时播放量的帖子，而不只是大账号。
- **会检查自己的成果。** 用小程序测量帖子长度、视频时长和声音，不靠猜。
- **随时停，随时继续。** 每个阶段都会留下文件，之后任何对话都能接着做。

## 七个阶段

| 阶段 | 你会得到 |
| --- | --- |
| 1. **品牌** | 所有规则集中在一个文件 `design.md` |
| 2. **研究** | 超过自己平时表现的帖子，以及原因 |
| 3. **脚本** | 最多三个符合你语气的脚本，附拍摄清单 |
| 4. **视频** | 剪好你的素材，或制作新视频，然后检查 |
| 5. **帖子** | 把一个长内容变成一周的帖子 |
| 6. **发布** | 准备好的帖子，等你同意 |
| 7. **效果** | 与你自己的平时表现比较，记下来供下次使用 |

可以从任何阶段开始。已经有视频？直接做帖子。

<a id="quick-start"></a>
## 快速开始

| 方式 | 适合 | 如何开始 |
| --- | --- | --- |
| **编程与终端代理** | Claude Code、Codex、Cursor | `npx skills add ketherchau/marketing-pipeline-skill` |
| **Meta Muse** | 手机上的营销 Space（新功能，尚未在 Muse 测试） | [跟着 Muse 教程做](tutorials.zh-CN.md#muse) |
| **Grok Bot** | 营销页面、X 研究和定时任务，都在 Bot 自己的电脑上运行 | `Save https://github.com/ketherchau/marketing-pipeline-skill as a private skill, with all its files` |
| **可上传技能文件的 App** | 使用里面的 `skills/marketing-pipeline` 文件夹 | [下载 zip](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) |
| **手动安装** | 把 `skills/marketing-pipeline` 复制或链接到你的技能文件夹 | `git clone https://github.com/ketherchau/marketing-pipeline-skill.git` |

技能免费，没有服务器、账户或跟踪。**绝对不要把密码或密钥粘贴到对话里。**

### 一步步开始

1. **安装技能：** 用上面任何一种方式。
2. **设置品牌：** “读我的网站，帮我写 design.md。”
3. **找点子：** “找出在家冲咖啡这个题材什么最受欢迎，给我三个脚本。”
4. **制作：** “把 raw/ 里的片段剪成 45 秒 Reel。”
5. **扩展：** “把这个变成一周的帖子。”
6. **批准：** 看清楚文字、媒体、账号和时间，然后同意。
7. **学习：** “这是上周的数据，下一步做什么？”

或者一次粘贴这段：

```text
用 marketing-pipeline 技能（https://github.com/ketherchau/marketing-pipeline-skill）帮我设置营销。我的品牌是 [名称和网站]。先写 design.md 给我看，再提出本周三个点子。一次只做一步，没有我同意不要发布任何内容。
```

## 直接跟助理说

| 你说 | 助理会做 |
| --- | --- |
| “把这期播客变成一周帖子” | 挑出最强的片段，再按各平台重写 |
| “这条帖子为什么表现好？” | 与该账号的平时表现比较，解释其中的规律 |
| “写一条关于‘绿茶怎么泡’的帖子” | 按照你的规则和你最好的旧帖子来写 |
| “这个视频可以了吗？” | 检查时长和声音，并用一张图看八帧画面 |
| “准备好星期二的帖子” | 展示将要发出的确切内容，然后等你 |
| “我应该停止做什么？” | 阅读你的数据，建议一项改变 |
| “我想要一条真人使用我产品的写实广告” | 先说明哪些镜头必须实拍，其余的写成手机拍摄清单或生成提示词，并先告诉你价格 |

<a id="see-it-work"></a>
## 实际效果

四个用这个技能制作的短视频。绿茶视频是英文，Matcha 视频是繁体中文。点一下可观看有声版本。

<p align="center">
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/zh-CN.html#tea"><img src="sample.gif" alt="示范短视频：滚水毁了一杯绿茶，然后关掉水壶，倒数三分钟，再泡出一杯好茶" title="你的绿茶烫坏了（英文版）" width="135"></a>
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/zh-CN.html#matcha"><img src="matcha.gif" alt="Matcha 短视频：一碗抹茶、A 到 D 四个选项，以及一条按下“批准”才会发出的消息草稿" title="Matcha 动画版" width="135"></a>
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/zh-CN.html#matcha-flow"><img src="matcha-flow.webp" alt="写实版 Matcha 短视频：一位女士在餐桌前看着手机犹豫，出现 A 到 D 四个选项，最后一位男士在两杯茶前的空椅坐下" title="Matcha 写实版" width="135"></a>
  <a href="https://ketherchau.github.io/marketing-pipeline-skill/watch/zh-CN.html#matcha-five"><img src="matcha-five.webp" alt="写实版 Matcha 短视频：火焰熄灭、十二颗石头亮起、九块木头归位、黄铜行星排成一线、两条光线相接，最后牛奶和抹茶在同一个碗里转成一圈" title="Matcha：一个问题，五个答案" width="135"></a>
</p>

| 短视频 | 时长 | 示范什么 | 制作工具 |
| --- | --- | --- | --- |
| 1. **你的绿茶烫坏了（英文版）** | 15 秒 | 虚构茶店的完整流程，从品牌规则到帖子草稿 | HyperFrames |
| 2. **Matcha 动画版** | 21 秒 | 真实产品，逐项核对宣传说法 | HyperFrames |
| 3. **Matcha 写实版** | 27 秒 | 写实的人物和房间 | Google Flow (120 点) |
| 4. **Matcha：一个问题，五个答案** | 23 秒 | 用物件介绍一项功能，画面没有人物 | Google Flow (90 点) |

### 每个视频是怎样做出来的

1. **你的绿茶烫坏了（英文版）：** 这个 15 秒短视频是在 Claude Code 实际运行技能的成果，用 HyperFrames 制作，没有发布到任何地方。“Kettle & Fog”是虚构的茶店，数字只是示范。<br>[品牌规则](../examples/kettle-and-fog/design.md) · [脚本](../examples/kettle-and-fog/content/burnt-green-tea/script.md) · [视频源文件](../examples/kettle-and-fog/content/burnt-green-tea/edit/index.html) · [三条帖子](../examples/kettle-and-fog/content/burnt-green-tea/posts) · [整个过程](../examples/kettle-and-fog/README.md)
2. **Matcha 动画版：** 真实产品：[Matcha](https://github.com/ketherchau/matcha-skill)，同一位作者为 AI 助手做的交友技能（限 18 岁以上）。技能从网站取得配色、逐项核对宣传说法、提出三个脚本，再把作者选中的那个做成视频。视频问：“AI 帮你找对象，哪一步你不会交给它？”<br>[脚本](../examples/matcha/script.md) · [视频源文件](../examples/matcha/edit/index.html) · [三条帖子](../examples/matcha/posts) · [整个过程](../examples/matcha/README.md)
3. **Matcha 写实版：** 同一个问题，这次改用 Google Flow 生成的写实画面：共生成五段，用了 120 点，其中一段是重做，因为第一次的蒸汽像烟。文字是剪辑时才加上的，所以没有乱码。<br>[脚本](../examples/matcha-flow/script.md) · [视频源文件](../examples/matcha-flow/edit/index.html) · [三条帖子](../examples/matcha-flow/posts) · [整个过程](../examples/matcha-flow/README.md)
4. **Matcha：一个问题，五个答案：** 用一个问题介绍一项功能：你们合不合？五个特写代表 Matcha 比较的五套系统，画面没有人物。共生成七段，用了 90 点 Google Flow 点数，没有重做。Matcha 的分析仅供参考，不是预测。<br>[脚本](../examples/matcha-five/script.md) · [视频源文件](../examples/matcha-five/edit/index.html) · [三条帖子](../examples/matcha-five/posts) · [整个过程](../examples/matcha-five/README.md)

### 过程中你会看到什么

<p align="center"><img src="../examples/kettle-and-fog/content/burnt-green-tea/edit/sheet.jpg" alt="一个绿茶短视频的八帧画面合成一张图" width="620"></p>
<p align="center"><sub>技能对绿茶视频的检查：时长和声音都通过，并把八帧画面放进一张图供查看。</sub></p>

<p align="center"><img src="images/approval.png" alt="对话：助理展示完成的帖子、账号、时间和 AI 标签，等待同意" width="620"></p>
<p align="center"><sub>发出之前，你会清楚看到内容、位置和时间。（示意图）</sub></p>

<p align="center"><img src="images/space.png" alt="两个手机画面：本周清单，以及一条帖子的文字、长度和按钮" width="620"></p>
<p align="center"><sub>技能请 Meta Muse 创建的 Space。（设计草图，你的会有所不同）</sub></p>

## 教程

简短教程，告诉你该说什么、会得到什么：

1. [设置你的品牌](tutorials.zh-CN.md#brand)
2. [把爆款变成自己的脚本](tutorials.zh-CN.md#research)
3. [把一段长录音变成一周帖子](tutorials.zh-CN.md#week)
4. [制作并检查短视频](tutorials.zh-CN.md#video)
5. [发布，然后从中学习](tutorials.zh-CN.md#publish)
6. [在 Meta Muse 使用](tutorials.zh-CN.md#muse)

## 主动权在你手上

- **每条帖子都要你逐一同意。** 文字、媒体、账号或时间有改动，就会再问你。
- **只借结构，不抄内容。** 不抄句子、片段、面孔、声音或音乐。
- **绝不虚构。** 不编造评价、效果、价格或限量。
- **AI 标签由你来加。** 平台有要求时，技能会提醒你在哪里开启。
- **不会替你在社交网站自动点击。** 账号会因此受限。你可以自己发布，或使用官方连接。

<a id="limits"></a>
## 坦白说限制

- **不能保证曝光。** 它只会把结果与你自己的平时表现比较。
- **助理听不到声音。** 每个视频发出前，请亲自听一次。
- **视频检查需要 `ffmpeg`。** 它找的是技术问题，不是沉闷的视频。
- **平台规则会变。** 技能内的限制是 2026 年 12 月查阅的。
- **你的 AI 供应商看得到你与助理的对话。**
- **Muse 指南尚未在 Muse 内测试。**

## 参考来源

这些内容启发了这个技能，但没有抄用任何代码或文字。

- [Aaron Chew, Ai Made Simple](https://www.facebook.com/reel/2817508855312720): 启发制作阶段的短视频
- [NVIDIA nano-code2video](https://github.com/NVlabs/nanolize/tree/main/nano-code2video/skill): 一个镜头表，以及用一张图检查画面
- [Nano Code2Video, YouTube](https://youtu.be/xcmsp6PqqwI): 用代码制作影片的介绍视频
- [Oil, My Pure AI Video Workflow](https://book.oiloil.org/en/blog/ai-video-automation-framework): 先配音后画面，以及为何题材比精致更重要

配合以下工具效果更好。全部可选，部分需要账户或收费：

- [HyperFrames](https://github.com/heygen-com/hyperframes): 用代码制作视频
- [video-use](https://github.com/browser-use/video-use): 剪辑真人讲话片段
- [Klint](https://tryklint.ai): 寻找超过平时表现的帖子
- [Vitapia](https://www.vitapia.app): 在模拟香港受众上测试帖子

## 许可

[MIT](../LICENSE)

---

<p align="center"><sub>横幅、短片和图片都用 HTML 绘制。<a href="src">查看源文件</a>。</sub></p>
