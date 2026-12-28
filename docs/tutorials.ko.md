# 튜토리얼

[English](tutorials.md) · [繁體中文](tutorials.zh-TW.md) · [简体中文](tutorials.zh-CN.md) · [日本語](tutorials.ja.md) · **한국어** · [Español](tutorials.es.md) · [Français](tutorials.fr.md) · [Deutsch](tutorials.de.md) · [Português (Brasil)](tutorials.pt-BR.md) · [Tiếng Việt](tutorials.vi.md)

[README로 돌아가기](README.ko.md)

짧은 안내 여섯 가지입니다. 첫 번째를 먼저 하고, 나머지는 원하는 순서로 하세요. "Kettle & Fog"는 가상의 찻집이며 수치는 예시입니다.

1. [브랜드 설정하기](#brand)
2. [잘된 게시물로 내 대본 만들기](#research)
3. [긴 녹음 하나를 일주일 치 게시물로 만들기](#week)
4. [짧은 영상 만들고 점검하기](#video)
5. [발행하고 결과에서 배우기](#publish)
6. [Meta Muse에서 쓰기](#muse)

<a id="brand"></a>
## 1. 브랜드 설정하기

**준비물:** 내 웹사이트, 또는 마음에 드는 지난 게시물 다섯 개에서 열 개.

1. 이렇게 말하세요. "내 사이트를 읽고 design.md를 써 줘. 사이트는 ..."
2. 어시스턴트가 색상과 글꼴은 사이트 코드에서, 말투는 내가 쓴 문장에서 가져옵니다.
3. 찾을 수 없는 것만 묻습니다. 누구를 위한 것인지, 꼭 기억해야 할 한 가지, 승인된 표현, 절대 하고 싶지 않은 말입니다.
4. 결과를 읽고 어색한 부분을 고친 뒤 승인하세요. 이후 모든 단계가 이 파일을 따릅니다.

쓸모 있는 규칙은 어겼는지 알 수 있는 규칙입니다. "'디톡스'라고 말하지 않기"는 통하지만 "친근하게"는 통하지 않습니다.

**얻는 것:** `marketing/<brand>/design.md`

<a id="research"></a>
## 2. 잘된 게시물로 내 대본 만들기

큰 계정의 백만 조회수는 평범한 날일 수 있습니다. **그 계정 자신의** 평소 조회수를 넘은 게시물을 찾으세요.

1. 계정마다 최근 게시물을 열 개쯤, 평범한 것도 포함해 `posts.csv` 파일에 모읍니다.

   ```csv
   account,url,views
   teashop,p5,980
   teashop,p6,4700
   teashop,p7,1000
   ```

2. 이렇게 말하세요. "posts.csv에서 유독 잘된 게시물을 찾고 대본 세 개를 줘." 예시 찻집의 게시물 열 개로 점검하면 이렇게 나옵니다.

   ```text
     4.5x       4,700 vs usual 1,035  teashop  p6
   ```

3. 어시스턴트가 그 게시물이 잘된 이유로 보이는 점을 설명합니다. 첫 줄, 약속, 순서입니다.
4. 문장이 아니라 패턴만 빌린 대본을 최대 세 개 제안합니다. 하나를 고르세요.

| 시간 | 말 | 시작하는 단어 | 화면 글자 |
|---|---|---|---|
| 0-2초 | 녹차를 태우고 계시네요. | 녹차를 | 차를 태우나요? |
| 2-9초 | 끓는 물은 차를 쓰게 만듭니다. | 끓는 | 너무 뜨거우면 쓴맛 |
| 9-16초 | 불을 끄고 3분 기다린 뒤 부으세요. | 불을 | 3분 기다리기 |
| 끝 | 오늘 밤 해 보세요. | 오늘 | 오늘 밤 |

**얻는 것:** `content/<name>/script.md`. 시간은 이 표에만 적기 때문에 화면, 자막, 소리가 어긋나지 않습니다.

<a id="week"></a>
## 3. 긴 녹음 하나를 일주일 치 게시물로 만들기

**준비물:** 팟캐스트, 강연, 라이브 방송, 긴 영상, 또는 그 녹취록.

1. 이렇게 말하세요. "이걸 일주일 치 게시물로 만들어 줘."
2. 어시스턴트가 따로 떼어 놓아도 말이 되는 장면을 시간과 함께 나열합니다.
3. 장면마다 가장 알맞은 형식을 **하나만** 고릅니다. 짧은 영상, 캐러셀, 스레드, 블로그 글 중 하나입니다. 좋은 장면이 셋뿐이면 열다섯 개가 아니라 세 개를 만듭니다.
4. 각각을 그 플랫폼에서 읽는 방식에 맞게 다시 쓰고 길이를 확인합니다.

   ```text
   ok   threads.md [58]
   ok   x.md [58]
   ```

5. 일주일 계획을 가장 좋은 것부터 `calendar.md`에 적습니다.

눈으로 세면 틀리기 쉽습니다. X에서는 한글 한 글자가 두 글자로, 링크는 23자로 계산됩니다.

<a id="video"></a>
## 4. 짧은 영상 만들고 점검하기

세 가지 방법이 있습니다.

- **직접 촬영합니다.** 어시스턴트가 촬영 목록을 주고, 편집안을 제안한 뒤 승인을 기다립니다.
- **어시스턴트가 코드로 만듭니다.** [HyperFrames](https://github.com/heygen-com/hyperframes)와 함께 쓰면 가장 좋습니다.
- **글자와 이미지만 씁니다.** 스킬에 작은 예비 도구가 들어 있습니다. `ffmpeg`와 Python 패키지 Pillow가 필요합니다.

[예시 영상 보기](https://ketherchau.github.io/marketing-pipeline-skill/watch/ko.html#backup)(11초, 소리 없음). 예비 도구에 다음 네 줄을 넣어 만들었습니다.

```python
SHOTS = [                         # 초, 제목, 작은 줄, 이미지 또는 None
    (2.5, "You're burning your green tea", "", None),
    (3.0, "Boiling water turns it bitter", "", None),
    (3.0, "Kettle off. Wait 3 minutes.", "Then pour", None),
    (2.5, "Try it tonight", "Kettle & Fog", None),
]
```

모든 영상은 마지막에 같은 점검을 거칩니다.

```text
ok   final.mp4 1080x1920 30/1 fps 11.00s
     note: no sound track
     look at sheet.jpg, left to right: 0.5s, 1.9s, 3.4s, 4.8s, 6.2s, 7.6s, 9.1s, 10.5s
```

<img src="images/video-check.jpg" alt="예시 영상의 여덟 장면을 모은 이미지" width="620">

길이가 틀리거나, 소리와 화면의 길이가 다르거나, 소리가 없거나 깨지면 통과하지 못합니다. 한 장으로 모은 이미지는 숫자로 알 수 없는 것을 판단하는 데 씁니다. 첫 장면이 잘 읽히나요? 자막이 또렷한가요? 내 브랜드처럼 보이나요? 어시스턴트는 소리를 듣지 못하니 직접 한 번 들어 보세요.

<a id="publish"></a>
## 5. 발행하고 결과에서 배우기

<img src="images/approval.png" alt="어시스턴트가 완성된 게시물을 보여 주고 승인을 기다리는 대화" width="620">

1. 이렇게 말하세요. "차 게시물 준비해 줘." 글, 미디어, 계정, 시간, AI 라벨이 그대로 표시됩니다.
2. 승인하거나 수정을 요청하세요. 하나라도 바뀌면 다시 묻습니다.
3. 직접 올리거나, 이미 설정해 둔 공식 연결로 올리세요. 스킬은 Facebook, Instagram, Threads를 대신 클릭하지 않습니다. 그 때문에 계정이 제한될 수 있습니다.
4. 이틀쯤 뒤, 그리고 일주일 뒤에 이렇게 말하세요. "수치는 이래."
5. 어시스턴트가 게시물마다 **내 계정의** 평소 성과와 비교하고, `playbook.md`에 한 줄을 적고, 다음에 바꿀 점 하나를 제안합니다.

잘 만든 게시물인데 같은 주제가 계속 반응이 없다면, 편집보다 주제를 먼저 바꾸세요.

<a id="muse"></a>
## 6. Meta Muse에서 쓰기

> Muse 안내서는 새로 만든 것이며 아직 Muse 안에서 테스트하지 않았습니다. 문제가 있으면 [이슈를 남겨 주세요](https://github.com/ketherchau/marketing-pipeline-skill/issues).

Muse에는 스킬 설치 버튼이 없으므로 채팅으로 건네줍니다.

1. 브랜드를 채워 넣고 Muse에 이렇게 보내세요.

   ```text
   https://github.com/ketherchau/marketing-pipeline-skill 를 skills/marketing-pipeline/SKILL.md와 references/muse.md까지 포함해 읽어 줘. skills/marketing-pipeline 폴더를 marketing-pipeline이라는 워크스페이스 스킬로 저장해 줘. 그다음 내 브랜드 [이름과 웹사이트]에 맞게 설정하고, 거기에 설명된 마케팅 Space를 만들어 줘. 아무것도 게시하지 마.
   ```

   Muse가 링크를 열지 못하면 [zip을 내려받아](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) 첨부하세요.

2. Space를 엽니다. 아이디어를 하나 추가하고, 닫았다가 다시 열어 저장됐는지 확인하세요.
3. 그 뒤로는 어떤 채팅에서든 "내 marketing-pipeline 스킬을 써 줘"라고 말하면 됩니다.

<img src="images/space.png" alt="휴대폰 화면 두 개: 오늘 목록, 그리고 글과 길이와 버튼이 있는 게시물" width="620">

이 그림은 스킬이 Muse에 전달하는 설계의 스케치입니다. 실제 모습은 다릅니다.

- "Mark ready"는 초안이 괜찮다는 뜻이며, 아무것도 게시하지 않습니다.
- Space를 누군가에게 보여 주려면 비공개로 초대하세요. 공개 링크를 쓰면 아직 올리지 않은 게시물까지 함께 복사됩니다.

전체 안내서는 [muse.md](../skills/marketing-pipeline/references/muse.md)(영어)에 있습니다.
