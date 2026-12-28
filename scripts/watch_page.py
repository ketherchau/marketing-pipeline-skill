"""The watch page (GitHub Pages) in ten languages: words in W, layout in build_watch().

readme_i18n.py writes the pages and checks them. Change "en" first, then every other language.
"words" and "tea_words" are the on-screen text of the films; None where the film is already in that language.
"""
from __future__ import annotations

SITE = "https://ketherchau.github.io/marketing-pipeline-skill/"
GITHUB = "https://github.com/ketherchau/marketing-pipeline-skill"

W: dict[str, dict] = {
"en": {
 "title": "Watch the films", "intro": "Example films for the {skill}, which takes a brand from its rules to finished posts. Press play for sound.", "skill": "Marketing Pipeline skill",
 "summary": "The words in English",
 "flow": ("Matcha, with realistic footage", "27 seconds, words in Traditional Chinese, no speech. Made with Google Flow. Matcha is a dating skill for adults, 18 and over.", "See the prompts, cost and posts"),
 "five": ("Matcha, five answers to one question", "23 seconds, words in Traditional Chinese, no speech. Made with Google Flow. Matcha is a dating skill for adults, 18 and over. Its readings are for fun, not a prediction."),
 "five_words": ["Do you two match? Ask five systems.", "BaZi: do your five elements complete each other?", "Zi Wei Dou Shu: are your life stars in step?", "Qimen Dunjia: do your palaces support each other or clash?", "Signs and planets: are the aspects easy?", "Human Design: do your channels connect?", "Five part scores, one total. You both see the same number.", "Their birth date and time are not shown to you.", "Which one do you believe? Tell me in the comments."],
 "matcha": ("Matcha, animated", "21 seconds, words in Traditional Chinese, no speech. Matcha is a dating skill for adults, 18 and over.", "See the script, source and posts"),
 "first": ["This line was written by AI. Send it?", "AI finds you a date. Which step would you never hand over?"],
 "words": ["A: writing your intro. B: choosing someone. C: the first message. D: deciding whether to meet.", "I hesitate most over C. They think they are talking to you.", "Choose Co-pilot mode in Matcha: AI drafts, and it is sent only after your yes.", "D is always yours.", "Which is your line? Comment A, B, C or D."],
 "tea": ("You're burning your green tea", "15 seconds, in English, no speech. Kettle &amp; Fog is a made-up tea shop used to show one full run of the skill.", "See the whole run"),
 "tea_words": None,
 "tea_zh": ("The same tea film in Traditional Chinese", "15 seconds, no speech."),
 "stages": ("One idea through seven stages", "18 seconds, silent. A request to turn a tea tasting into a week of posts goes from brand rules to an approval stamp."),
 "backup": ("Made with the backup tool", "11 seconds, silent, in English. What the skill can still make from four lines of text when no video tool is installed.", "See the four lines"),
 "footer": "MIT licence.", "get": "Get the skill on GitHub"},
"zh-TW": {
 "title": "觀看短片", "intro": "{skill}的示範短片。這個技能帶品牌由訂立規則一直做到完成貼文。按播放可聽聲音。", "skill": "Marketing Pipeline 技能",
 "summary": "片中文字",
 "flow": ("Matcha 寫實版", "27 秒，繁體中文字幕，沒有旁白。以 Google Flow 製作。Matcha 是交友技能，限 18 歲以上。", "查看提示詞、成本和貼文"),
 "five": ("Matcha：一個問題，五個答案", "23 秒，繁體中文字幕，沒有旁白。以 Google Flow 製作。Matcha 是交友技能，限 18 歲以上。分析純屬參考，不是預測。"),
 "five_words": None,
 "matcha": ("Matcha 動畫版", "21 秒，繁體中文字幕，沒有旁白。Matcha 是交友技能，限 18 歲以上。", "查看腳本、原始檔和貼文"),
 "first": None, "words": None,
 "tea": ("你的綠茶燙壞了（英文版）", "15 秒，英文字幕，沒有旁白。Kettle &amp; Fog 是虛構的茶店，用來示範技能的完整流程。", "查看整個過程"),
 "tea_words": None,
 "tea_zh": ("你的綠茶燙壞了（繁體中文版）", "15 秒，沒有旁白。"),
 "stages": ("一個點子，七個階段", "18 秒，無聲。把品茶會變成一週貼文的要求，由品牌規則一直走到批准印章。"),
 "backup": ("用後備工具製作", "11 秒，無聲，英文。沒有安裝影片工具時，技能仍可用四行文字做出這樣的短片。", "查看那四行文字"),
 "footer": "MIT 授權。", "get": "在 GitHub 取得技能"},
"zh-CN": {
 "title": "观看短片", "intro": "{skill}的示范短片。这个技能带品牌从制定规则一直做到完成帖子。按播放可听声音。", "skill": "Marketing Pipeline 技能",
 "summary": "片中文字（简体中文）",
 "flow": ("Matcha 写实版", "27 秒，繁体中文字幕，没有旁白。用 Google Flow 制作。Matcha 是交友技能，限 18 岁以上。", "查看提示词、成本和帖子"),
 "five": ("Matcha：一个问题，五个答案", "23 秒，繁体中文字幕，没有旁白。用 Google Flow 制作。Matcha 是交友技能，限 18 岁以上。分析仅供参考，不是预测。"),
 "five_words": ["你们合不合？问五套系统。", "八字：五行，互不互补？", "紫微斗数：命宫主星，合不合拍？", "奇门遁甲：宫位，相生还是相克？", "星座行星：行星相位，顺不顺？", "人类图：两人的通道，接不接得通？", "五个分项，一个总分。两个人看到同一个数字。", "对方的出生日期和时间，不会给你看。", "你信哪一套？留言告诉我。"],
 "matcha": ("Matcha 动画版", "21 秒，繁体中文字幕，没有旁白。Matcha 是交友技能，限 18 岁以上。", "查看脚本、源文件和帖子"),
 "first": ["这句是 AI 写的。要发送吗？", "AI 帮你找对象，哪一步你不会交给它？"],
 "words": ["A：写自我介绍。B：挑选对象。C：发第一句消息。D：决定见不见面。", "我最犹豫的是 C。对方以为在跟你说话。", "在 Matcha 选 Co-pilot 模式：AI 写草稿，你点头才发送。", "D 永远由你决定。", "你的底线是哪一个？留言 A、B、C 或 D。"],
 "tea": ("你的绿茶烫坏了（英文版）", "15 秒，英文字幕，没有旁白。Kettle &amp; Fog 是虚构的茶店，用来示范技能的完整流程。", "查看整个过程"),
 "tea_words": ["你的绿茶烫坏了", "100°C，滚水会让茶变得苦涩", "关掉水壶，打开盖子", "等三分钟", "现在冲茶", "今晚试试。Kettle &amp; Fog"],
 "tea_zh": ("同一条绿茶短片，繁体中文版", "15 秒，没有旁白。"),
 "stages": ("一个点子，七个阶段", "18 秒，无声。把品茶会变成一周帖子的请求，从品牌规则一直走到批准印章。"),
 "backup": ("用后备工具制作", "11 秒，无声，英文。没有安装视频工具时，技能仍可用四行文字做出这样的短片。", "查看那四行文字"),
 "footer": "MIT 许可。", "get": "在 GitHub 获取技能"},
"ja": {
 "title": "動画を見る", "intro": "{skill}で作った見本の動画です。ブランドのルール作りから投稿の完成までを進めるスキルです。再生すると音が出ます。", "skill": "Marketing Pipeline スキル",
 "summary": "画面の文字の日本語訳",
 "flow": ("Matcha、実写風", "27 秒。文字は繁体字中国語、ナレーションなし。Google Flow で制作。Matcha は 18 歳以上向けの出会いスキルです。", "プロンプト、費用、投稿を見る"),
 "five": ("Matcha、一つの問いに五つの答え", "23 秒。文字は繁体字中国語、ナレーションなし。Google Flow で制作。Matcha は 18 歳以上向けの出会いスキルです。相性分析は楽しむためのもので、予言ではありません。"),
 "five_words": ["二人の相性は？ 五つの占術に聞く。", "八字：五行は補い合う？", "紫微斗数：命宮の主星は息が合う？", "奇門遁甲：宮は相生、それとも相剋？", "星座と惑星：アスペクトは良好？", "ヒューマンデザイン：二人のチャネルはつながる？", "五つの項目別スコアと、一つの総合スコア。二人が見る数字は同じ。", "相手の生年月日と出生時刻は表示されません。", "あなたはどれを信じる？ コメントで教えてください。"],
 "matcha": ("Matcha、アニメーション", "21 秒。文字は繁体字中国語、ナレーションなし。Matcha は 18 歳以上向けの出会いスキルです。", "台本、ソース、投稿を見る"),
 "first": ["この一文は AI が書きました。送りますか？", "AI が相手を探すなら、絶対に任せないのはどの段階？"],
 "words": ["A：自己紹介を書く。B：相手を選ぶ。C：最初のメッセージを送る。D：会うかどうかを決める。", "いちばん迷うのは C。相手はあなたと話していると思っています。", "Matcha で Co-pilot モードを選ぶと、AI は下書きだけ。あなたが承認してから送られます。", "D を決めるのは、いつもあなた。", "あなたの線引きはどれ？A、B、C、D でコメントしてください。"],
 "tea": ("その緑茶、熱すぎます", "15 秒。文字は英語、ナレーションなし。Kettle &amp; Fog は、スキルの全工程を見せるための架空のお茶屋です。", "全体の流れを見る"),
 "tea_words": ["その緑茶、熱すぎます", "100°C。熱湯ではお茶が苦くなります", "ケトルのスイッチを切り、ふたを開ける", "三分待つ", "ここで注ぐ", "今夜試してみて。Kettle &amp; Fog"],
 "tea_zh": ("同じお茶の動画、繁体字中国語版", "15 秒、ナレーションなし。"),
 "stages": ("一つのアイデアが七つの段階を通るまで", "18 秒、音なし。お茶の試飲会を一週間分の投稿にする依頼が、ブランドルールから承認スタンプまで進みます。"),
 "backup": ("予備ツールで作った動画", "11 秒、音なし、英語。動画ツールが入っていなくても、四行の文字からここまで作れます。", "その四行を見る"),
 "footer": "MIT ライセンス。", "get": "GitHub でスキルを入手"},
"ko": {
 "title": "영상 보기", "intro": "{skill}로 만든 예시 영상입니다. 브랜드 규칙부터 완성된 게시물까지 이어 주는 스킬입니다. 재생하면 소리가 나옵니다.", "skill": "Marketing Pipeline 스킬",
 "summary": "화면 글자 한국어 번역",
 "flow": ("Matcha, 실사풍", "27초. 글자는 번체 중국어, 내레이션 없음. Google Flow로 제작했습니다. Matcha는 만 18세 이상을 위한 데이팅 스킬입니다.", "프롬프트, 비용, 게시물 보기"),
 "five": ("Matcha, 질문 하나에 다섯 가지 답", "23초. 글자는 번체 중국어, 내레이션 없음. Google Flow로 제작했습니다. Matcha는 만 18세 이상을 위한 데이팅 스킬입니다. 분석은 재미로 보는 것이며 예언이 아닙니다."),
 "five_words": ["두 사람은 잘 맞을까? 다섯 가지 체계에 물어보세요.", "팔자: 오행이 서로를 채워 줄까?", "자미두수: 명궁의 주성이 잘 맞을까?", "기문둔갑: 궁이 상생일까, 상극일까?", "별자리와 행성: 행성의 각도가 순조로울까?", "휴먼 디자인: 두 사람의 채널이 이어질까?", "항목별 점수 다섯 개, 총점 하나. 두 사람이 보는 숫자는 같습니다.", "상대의 생년월일과 태어난 시간은 보여 주지 않습니다.", "당신은 무엇을 믿나요? 댓글로 알려 주세요."],
 "matcha": ("Matcha, 애니메이션", "21초. 글자는 번체 중국어, 내레이션 없음. Matcha는 만 18세 이상을 위한 데이팅 스킬입니다.", "대본, 소스, 게시물 보기"),
 "first": ["이 문장은 AI가 썼습니다. 보낼까요?", "AI가 상대를 찾아 준다면, 절대 맡기지 않을 단계는?"],
 "words": ["A: 자기소개 쓰기. B: 상대 고르기. C: 첫 메시지 보내기. D: 만날지 정하기.", "가장 망설여지는 것은 C입니다. 상대는 당신과 이야기한다고 생각합니다.", "Matcha에서 Co-pilot 모드를 고르면 AI는 초안만 쓰고, 당신이 승인해야 전송됩니다.", "D는 언제나 당신이 정합니다.", "당신의 선은 어디인가요? A, B, C, D로 댓글을 남겨 주세요."],
 "tea": ("녹차를 너무 뜨겁게 우리고 있어요", "15초. 글자는 영어, 내레이션 없음. Kettle &amp; Fog는 스킬의 전체 과정을 보여 주려고 만든 가상의 찻집입니다.", "전체 과정 보기"),
 "tea_words": ["녹차를 너무 뜨겁게 우리고 있어요", "100°C. 끓는 물은 차를 쓰게 만듭니다", "주전자를 끄고 뚜껑을 여세요", "3분 기다리세요", "이제 따르세요", "오늘 밤 해 보세요. Kettle &amp; Fog"],
 "tea_zh": ("같은 녹차 영상, 번체 중국어판", "15초, 내레이션 없음."),
 "stages": ("아이디어 하나가 일곱 단계를 지나는 과정", "18초, 소리 없음. 차 시음회를 일주일 치 게시물로 만들어 달라는 요청이 브랜드 규칙에서 승인 도장까지 갑니다."),
 "backup": ("예비 도구로 만든 영상", "11초, 소리 없음, 영어. 영상 도구가 없어도 글 네 줄로 이 정도까지 만들 수 있습니다.", "그 네 줄 보기"),
 "footer": "MIT 라이선스.", "get": "GitHub에서 스킬 받기"},
"es": {
 "title": "Mira los vídeos", "intro": "Vídeos de ejemplo de la {skill}, que lleva una marca desde sus reglas hasta las publicaciones terminadas. Dale a reproducir para oírlos.", "skill": "skill Marketing Pipeline",
 "summary": "El texto en español",
 "flow": ("Matcha, con imágenes realistas", "27 segundos, texto en chino tradicional, sin voz. Hecho con Google Flow. Matcha es una skill de citas para mayores de 18.", "Ver los prompts, el coste y las publicaciones"),
 "five": ("Matcha, cinco respuestas a una pregunta", "23 segundos, texto en chino tradicional, sin voz. Hecho con Google Flow. Matcha es una skill de citas para mayores de 18. Sus lecturas son por diversión, no una predicción."),
 "five_words": ["¿Sois compatibles? Pregunta a cinco sistemas.", "BaZi: ¿se complementan vuestros cinco elementos?", "Zi Wei Dou Shu: ¿van al compás vuestras estrellas principales?", "Qimen Dunjia: ¿vuestros palacios se apoyan o chocan?", "Signos y planetas: ¿son favorables los aspectos?", "Diseño Humano: ¿conectan vuestros canales?", "Cinco puntuaciones parciales y una total. Los dos veis el mismo número.", "No se te muestran la fecha ni la hora de nacimiento de la otra persona.", "¿En cuál crees? Cuéntamelo en los comentarios."],
 "matcha": ("Matcha, animado", "21 segundos, texto en chino tradicional, sin voz. Matcha es una skill de citas para mayores de 18.", "Ver el guion, el código y las publicaciones"),
 "first": ["Esta frase la escribió la IA. ¿La envías?", "Si la IA te busca pareja, ¿qué paso no le dejarías nunca?"],
 "words": ["A: escribir tu presentación. B: elegir a la persona. C: enviar el primer mensaje. D: decidir si os veis.", "La que más dudas me da es la C. La otra persona cree que habla contigo.", "Elige el modo Co-pilot en Matcha: la IA escribe borradores y solo se envían con tu sí.", "La D siempre la decides tú.", "¿Cuál es tu límite? Comenta A, B, C o D."],
 "tea": ("Estás quemando tu té verde", "15 segundos, texto en inglés, sin voz. Kettle &amp; Fog es una tienda de té inventada para mostrar una ejecución completa de la skill.", "Ver todo el proceso"),
 "tea_words": ["Estás quemando tu té verde", "100 °C. El agua hirviendo lo amarga", "Apaga el hervidor y abre la tapa", "Espera tres minutos", "Ahora, sirve", "Pruébalo esta noche. Kettle &amp; Fog"],
 "tea_zh": ("El mismo vídeo del té, en chino tradicional", "15 segundos, sin voz."),
 "stages": ("Una idea a través de siete etapas", "18 segundos, sin sonido. La petición de convertir una cata de té en una semana de publicaciones va de las reglas de marca al sello de aprobación."),
 "backup": ("Hecho con la herramienta de reserva", "11 segundos, sin sonido, en inglés. Lo que la skill puede hacer con cuatro líneas de texto cuando no hay ninguna herramienta de vídeo instalada.", "Ver las cuatro líneas"),
 "footer": "Licencia MIT.", "get": "Consigue la skill en GitHub"},
"fr": {
 "title": "Voir les films", "intro": "Des films d'exemple du {skill}, qui mène une marque de ses règles jusqu'aux posts terminés. Lancez la lecture pour avoir le son.", "skill": "skill Marketing Pipeline",
 "summary": "Le texte en français",
 "flow": ("Matcha, en images réalistes", "27 secondes, texte en chinois traditionnel, sans voix. Réalisé avec Google Flow. Matcha est un skill de rencontre réservé aux 18 ans et plus.", "Voir les prompts, le coût et les posts"),
 "five": ("Matcha, cinq réponses à une question", "23 secondes, texte en chinois traditionnel, sans voix. Réalisé avec Google Flow. Matcha est un skill de rencontre réservé aux 18 ans et plus. Ses lectures sont là pour s'amuser, pas pour prédire."),
 "five_words": ["Êtes-vous compatibles ? Demandez à cinq systèmes.", "BaZi : vos cinq éléments se complètent-ils ?", "Zi Wei Dou Shu : vos étoiles principales sont-elles en accord ?", "Qimen Dunjia : vos palais se soutiennent-ils ou s'opposent-ils ?", "Signes et planètes : les aspects sont-ils favorables ?", "Human Design : vos canaux se connectent-ils ?", "Cinq scores partiels, un score total. Vous voyez tous les deux le même chiffre.", "La date et l'heure de naissance de l'autre ne vous sont pas montrées.", "Auquel croyez-vous ? Dites-le-moi en commentaire."],
 "matcha": ("Matcha, en animation", "21 secondes, texte en chinois traditionnel, sans voix. Matcha est un skill de rencontre réservé aux 18 ans et plus.", "Voir le script, la source et les posts"),
 "first": ["Cette phrase a été écrite par l'IA. L'envoyer ?", "Si l'IA vous cherche quelqu'un, quelle étape ne lui confieriez-vous jamais ?"],
 "words": ["A : écrire votre présentation. B : choisir la personne. C : envoyer le premier message. D : décider de se voir ou non.", "C'est C qui me fait le plus hésiter. L'autre croit parler avec vous.", "Choisissez le mode Co-pilot dans Matcha : l'IA rédige un brouillon, envoyé seulement avec votre accord.", "D, c'est toujours vous qui décidez.", "Où est votre limite ? Commentez A, B, C ou D."],
 "tea": ("Vous brûlez votre thé vert", "15 secondes, texte en anglais, sans voix. Kettle &amp; Fog est une boutique de thé fictive qui sert à montrer une exécution complète du skill.", "Voir tout le processus"),
 "tea_words": ["Vous brûlez votre thé vert", "100 °C. L'eau bouillante le rend amer", "Bouilloire éteinte, couvercle ouvert", "Attendez trois minutes", "Versez maintenant", "Essayez ce soir. Kettle &amp; Fog"],
 "tea_zh": ("Le même film sur le thé, en chinois traditionnel", "15 secondes, sans voix."),
 "stages": ("Une idée à travers sept étapes", "18 secondes, sans son. La demande de transformer une dégustation de thé en une semaine de posts va des règles de marque au tampon de validation."),
 "backup": ("Fait avec l'outil de secours", "11 secondes, sans son, en anglais. Ce que le skill peut encore faire avec quatre lignes de texte quand aucun outil vidéo n'est installé.", "Voir les quatre lignes"),
 "footer": "Licence MIT.", "get": "Obtenir le skill sur GitHub"},
"de": {
 "title": "Filme ansehen", "intro": "Beispielfilme zum {skill}, der eine Marke von ihren Regeln bis zu fertigen Beiträgen bringt. Zum Hören auf Abspielen drücken.", "skill": "Marketing-Pipeline-Skill",
 "summary": "Der Text auf Deutsch",
 "flow": ("Matcha, mit realistischen Aufnahmen", "27 Sekunden, Text in traditionellem Chinesisch, ohne Sprecher. Erstellt mit Google Flow. Matcha ist ein Dating-Skill ab 18.", "Prompts, Kosten und Beiträge ansehen"),
 "five": ("Matcha, fünf Antworten auf eine Frage", "23 Sekunden, Text in traditionellem Chinesisch, ohne Sprecher. Erstellt mit Google Flow. Matcha ist ein Dating-Skill ab 18. Die Deutungen sind zum Spaß, keine Vorhersage."),
 "five_words": ["Passt ihr zusammen? Frag fünf Systeme.", "BaZi: Ergänzen sich eure fünf Elemente?", "Zi Wei Dou Shu: Sind eure Hauptsterne im Einklang?", "Qimen Dunjia: Stützen sich eure Paläste oder stoßen sie sich ab?", "Sternzeichen und Planeten: Stehen die Aspekte günstig?", "Human Design: Verbinden sich eure Kanäle?", "Fünf Teilwerte, ein Gesamtwert. Ihr seht beide dieselbe Zahl.", "Geburtsdatum und Geburtszeit der anderen Person werden dir nicht gezeigt.", "Woran glaubst du? Schreib es in die Kommentare."],
 "matcha": ("Matcha, animiert", "21 Sekunden, Text in traditionellem Chinesisch, ohne Sprecher. Matcha ist ein Dating-Skill ab 18.", "Skript, Quelle und Beiträge ansehen"),
 "first": ["Diesen Satz hat KI geschrieben. Abschicken?", "Wenn KI dir ein Date sucht, welchen Schritt gibst du nie ab?"],
 "words": ["A: deine Vorstellung schreiben. B: die Person aussuchen. C: die erste Nachricht senden. D: entscheiden, ob ihr euch trefft.", "Bei C zögere ich am meisten. Die andere Person glaubt, mit dir zu sprechen.", "Wähle in Matcha den Co-pilot-Modus: KI schreibt Entwürfe, gesendet wird erst nach deinem Ja.", "D entscheidest immer du.", "Wo ist deine Grenze? Kommentiere A, B, C oder D."],
 "tea": ("Du verbrennst deinen grünen Tee", "15 Sekunden, Text auf Englisch, ohne Sprecher. Kettle &amp; Fog ist ein erfundener Teeladen, der einen ganzen Durchlauf des Skills zeigt.", "Den ganzen Durchlauf ansehen"),
 "tea_words": ["Du verbrennst deinen grünen Tee", "100 °C. Kochendes Wasser macht ihn bitter", "Wasserkocher aus, Deckel auf", "Drei Minuten warten", "Jetzt aufgießen", "Probier es heute Abend. Kettle &amp; Fog"],
 "tea_zh": ("Derselbe Teefilm in traditionellem Chinesisch", "15 Sekunden, ohne Sprecher."),
 "stages": ("Eine Idee durch sieben Schritte", "18 Sekunden, ohne Ton. Die Bitte, aus einer Teeverkostung eine Woche Beiträge zu machen, geht von den Markenregeln bis zum Freigabestempel."),
 "backup": ("Mit dem Ersatzwerkzeug gemacht", "11 Sekunden, ohne Ton, auf Englisch. Das schafft der Skill aus vier Textzeilen, wenn kein Videowerkzeug installiert ist.", "Die vier Zeilen ansehen"),
 "footer": "MIT-Lizenz.", "get": "Den Skill auf GitHub holen"},
"pt-BR": {
 "title": "Assista aos vídeos", "intro": "Vídeos de exemplo da {skill}, que leva uma marca das regras até os posts prontos. Aperte play para ouvir o som.", "skill": "skill Marketing Pipeline",
 "summary": "O texto em português",
 "flow": ("Matcha, com imagens realistas", "27 segundos, texto em chinês tradicional, sem narração. Feito com o Google Flow. Matcha é uma skill de namoro para maiores de 18.", "Ver os prompts, o custo e os posts"),
 "five": ("Matcha, cinco respostas para uma pergunta", "23 segundos, texto em chinês tradicional, sem narração. Feito com o Google Flow. Matcha é uma skill de namoro para maiores de 18. As leituras são por diversão, não uma previsão."),
 "five_words": ["Vocês combinam? Pergunte a cinco sistemas.", "BaZi: os cinco elementos de vocês se completam?", "Zi Wei Dou Shu: as estrelas principais de vocês estão em sintonia?", "Qimen Dunjia: os palácios de vocês se apoiam ou se chocam?", "Signos e planetas: os aspectos são favoráveis?", "Design Humano: os canais de vocês se conectam?", "Cinco notas parciais, uma nota total. Os dois veem o mesmo número.", "A data e a hora de nascimento da outra pessoa não são mostradas a você.", "Em qual você acredita? Conte nos comentários."],
 "matcha": ("Matcha, em animação", "21 segundos, texto em chinês tradicional, sem narração. Matcha é uma skill de namoro para maiores de 18.", "Ver o roteiro, o código e os posts"),
 "first": ["Esta frase foi escrita por IA. Enviar?", "Se a IA procurar alguém para você, qual etapa você nunca entregaria a ela?"],
 "words": ["A: escrever sua apresentação. B: escolher a pessoa. C: mandar a primeira mensagem. D: decidir se vão se encontrar.", "A que mais me faz hesitar é a C. A outra pessoa acha que está falando com você.", "Escolha o modo Co-pilot no Matcha: a IA escreve rascunhos e só envia depois do seu sim.", "A D é sempre decisão sua.", "Qual é o seu limite? Comente A, B, C ou D."],
 "tea": ("Você está queimando seu chá verde", "15 segundos, texto em inglês, sem narração. Kettle &amp; Fog é uma loja de chá fictícia usada para mostrar uma execução completa da skill.", "Ver o processo inteiro"),
 "tea_words": ["Você está queimando seu chá verde", "100 °C. Água fervendo deixa o chá amargo", "Desligue a chaleira e abra a tampa", "Espere três minutos", "Agora sirva", "Experimente hoje à noite. Kettle &amp; Fog"],
 "tea_zh": ("O mesmo vídeo do chá, em chinês tradicional", "15 segundos, sem narração."),
 "stages": ("Uma ideia por sete etapas", "18 segundos, sem som. O pedido de transformar uma degustação de chá em uma semana de posts vai das regras da marca ao carimbo de aprovação."),
 "backup": ("Feito com a ferramenta reserva", "11 segundos, sem som, em inglês. O que a skill ainda consegue fazer com quatro linhas de texto quando não há ferramenta de vídeo instalada.", "Ver as quatro linhas"),
 "footer": "Licença MIT.", "get": "Baixe a skill no GitHub"},
"vi": {
 "title": "Xem video", "intro": "Các video ví dụ của {skill}, giúp thương hiệu đi từ quy tắc đến bài đăng hoàn chỉnh. Nhấn phát để nghe tiếng.", "skill": "skill Marketing Pipeline",
 "summary": "Phần chữ bằng tiếng Việt",
 "flow": ("Matcha, hình ảnh như thật", "27 giây, chữ tiếng Trung phồn thể, không có lời thoại. Làm bằng Google Flow. Matcha là skill hẹn hò dành cho người từ 18 tuổi.", "Xem prompt, chi phí và bài đăng"),
 "five": ("Matcha, một câu hỏi, năm câu trả lời", "23 giây, chữ tiếng Trung phồn thể, không có lời thoại. Làm bằng Google Flow. Matcha là skill hẹn hò dành cho người từ 18 tuổi. Phân tích chỉ để vui, không phải lời tiên đoán."),
 "five_words": ["Hai bạn có hợp nhau không? Hãy hỏi năm hệ thống.", "Bát Tự: ngũ hành của hai bạn có bổ sung cho nhau không?", "Tử Vi Đẩu Số: sao chủ mệnh của hai bạn có hợp nhịp không?", "Kỳ Môn Độn Giáp: các cung tương sinh hay tương khắc?", "Cung hoàng đạo và hành tinh: góc chiếu có thuận không?", "Human Design: các kênh của hai bạn có nối được với nhau không?", "Năm điểm thành phần, một điểm tổng. Cả hai cùng thấy một con số.", "Ngày và giờ sinh của người kia không được hiển thị cho bạn.", "Bạn tin hệ thống nào? Hãy cho tôi biết ở phần bình luận."],
 "matcha": ("Matcha, bản hoạt hình", "21 giây, chữ tiếng Trung phồn thể, không có lời thoại. Matcha là skill hẹn hò dành cho người từ 18 tuổi.", "Xem kịch bản, mã nguồn và bài đăng"),
 "first": ["Câu này do AI viết. Gửi không?", "Nếu AI tìm người yêu cho bạn, bước nào bạn sẽ không bao giờ giao cho nó?"],
 "words": ["A: viết lời giới thiệu. B: chọn người. C: gửi tin nhắn đầu tiên. D: quyết định có gặp nhau không.", "Tôi do dự nhất ở C. Người kia tưởng đang nói chuyện với bạn.", "Chọn chế độ Co-pilot trong Matcha: AI viết nháp, bạn đồng ý thì mới gửi.", "D luôn do bạn quyết định.", "Giới hạn của bạn là bước nào? Hãy bình luận A, B, C hoặc D."],
 "tea": ("Bạn đang làm cháy trà xanh", "15 giây, chữ tiếng Anh, không có lời thoại. Kettle &amp; Fog là tiệm trà hư cấu, dùng để cho thấy trọn một lần chạy skill.", "Xem toàn bộ quá trình"),
 "tea_words": ["Bạn đang làm cháy trà xanh", "100°C. Nước sôi làm trà bị đắng", "Tắt ấm, mở nắp", "Đợi ba phút", "Giờ thì rót", "Thử ngay tối nay. Kettle &amp; Fog"],
 "tea_zh": ("Cùng video trà, bản tiếng Trung phồn thể", "15 giây, không có lời thoại."),
 "stages": ("Một ý tưởng đi qua bảy bước", "18 giây, không có tiếng. Yêu cầu biến buổi thử trà thành một tuần bài đăng đi từ quy tắc thương hiệu đến con dấu phê duyệt."),
 "backup": ("Làm bằng công cụ dự phòng", "11 giây, không có tiếng, bằng tiếng Anh. Khi chưa cài công cụ video, skill vẫn làm được thế này từ bốn dòng chữ.", "Xem bốn dòng đó"),
 "footer": "Giấy phép MIT.", "get": "Lấy skill trên GitHub"},
}

HTML_LANG = {"zh-TW": "zh-Hant", "zh-CN": "zh-Hans"}
CSS = """:root{--blue:#2340D9;--pink:#FFB3CF;--ink:#10153D;--yellow:#FFC62E}
*{box-sizing:border-box;margin:0}
body{background:#fff;color:var(--ink);font:17px/1.55 system-ui,-apple-system,sans-serif}
:lang(zh-Hant){font-family:"PingFang HK","PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif}
:lang(zh-Hans){font-family:"PingFang SC","Noto Sans SC","Microsoft YaHei",sans-serif}
:lang(ja){font-family:"Hiragino Sans","Noto Sans JP","Yu Gothic",sans-serif}
:lang(ko){font-family:"Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",sans-serif}
header{background:var(--blue);color:#fff;border-bottom:18px solid var(--pink)}
.in{max-width:1060px;margin:auto;padding:0 24px}
header .in{padding-top:56px;padding-bottom:44px}
h1{font-size:clamp(2.4rem,7vw,4.2rem);line-height:1;letter-spacing:-.03em;font-weight:800}
header p{margin-top:16px;max-width:56ch}
header a{color:#fff}
section{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:20px 48px;align-items:center;padding:52px 0;scroll-margin-top:8px}
section+section{border-top:2px solid #E6EAFB}
section.wide{grid-template-columns:minmax(0,1.6fr) minmax(0,1fr)}
video{display:block;width:100%;background:var(--ink);border-radius:10px;aspect-ratio:9/16}
.wide video{aspect-ratio:16/9}
section:target video{outline:6px solid var(--yellow)}
h2{font-size:1.7rem;line-height:1.15;letter-spacing:-.015em}
section p,details{margin-top:12px;max-width:60ch}
summary{cursor:pointer;font-weight:600}
ol{padding-left:1.3em;margin-top:8px}
main a{color:var(--blue)}
:focus-visible{outline:3px solid var(--yellow);outline-offset:3px}
nav{margin-top:20px;display:flex;flex-wrap:wrap;gap:4px 16px}
nav b{border-bottom:3px solid var(--yellow)}
footer{padding:28px 0 56px}
@media(max-width:720px){section,section.wide{grid-template-columns:1fr;padding:36px 0}video{max-width:400px;margin:auto}.wide video{max-width:none}}
"""


def watch_file(code: str) -> str:
    return "index.html" if code == "en" else f"watch/{code}.html"


def watch_url(code: str) -> str:
    return SITE if code == "en" else SITE + watch_file(code)


def build_watch(code: str, langs: list[tuple[str, str]]) -> str:
    t, base = W[code], "" if code == "en" else "../"

    def link(label: str, path: str) -> str:
        return f'<p><a href="{GITHUB}/{path}">{label}</a></p>'

    def words(lines: list[str] | None) -> str:
        return f"<details><summary>{t['summary']}</summary><ol>{''.join(f'<li>{x}</li>' for x in lines)}</ol></details>" if lines else ""

    def film(key: str, src: str, text: tuple[str, ...], more: str = "", wide: str = "") -> str:
        return f"""
<section id="{key}"{wide}>
<video controls playsinline preload="metadata" src="{base}{src}#t=0.1" aria-label="{text[0]}"></video>
<div>
<h2>{text[0]}</h2>
<p>{text[1]}</p>
{more}
</div>
</section>
"""

    # the first two lines are only in the realistic film; the animated one opens on the question
    flow_words = t["first"] + t["words"] if t["words"] else None
    matcha_words = t["first"][1:] + t["words"] if t["words"] else None
    tea = "examples/kettle-and-fog/content/burnt-green-tea/final"
    tutorial = "docs/tutorials.md" if code == "en" else f"docs/tutorials.{code}.md"
    readme = GITHUB if code == "en" else f"{GITHUB}/blob/main/docs/README.{code}.md"
    films = "".join([
        film("matcha-flow", "examples/matcha-flow/final.mp4", t["flow"], words(flow_words) + link(t["flow"][2], "tree/main/examples/matcha-flow")),
        film("matcha-five", "examples/matcha-five/final.mp4", t["five"], words(t["five_words"]) + link(t["flow"][2], "tree/main/examples/matcha-five")),
        film("matcha", "examples/matcha/final.mp4", t["matcha"], words(matcha_words) + link(t["matcha"][2], "tree/main/examples/matcha")),
        film("tea", f"{tea}.mp4", t["tea"], words(t["tea_words"]) + link(t["tea"][2], "tree/main/examples/kettle-and-fog")),
        film("tea-zh-TW", f"{tea}.zh-TW.mp4", t["tea_zh"]),
        film("stages", "docs/hero.mp4", t["stages"], wide=' class="wide"'),
        film("backup", "docs/example-video.mp4", t["backup"], link(t["backup"][2], f"blob/main/{tutorial}#video")),
    ])
    nav = "\n".join(f"<b>{n}</b>" if c == code else f'<a href="{base}{watch_file(c)}" lang="{HTML_LANG.get(c, c)}">{n}</a>' for c, n in langs)
    alternates = "\n".join(f'<link rel="alternate" hreflang="{HTML_LANG.get(c, c)}" href="{watch_url(c)}">' for c, _ in langs)
    intro = t["intro"].replace("{skill}", f'<a href="{readme}">{t["skill"]}</a>')
    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG.get(code, code)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}: Marketing Pipeline</title>
<meta name="description" content="{t["intro"].replace("{skill}", t["skill"])}">
<meta property="og:title" content="{t["title"]}: Marketing Pipeline">
<meta property="og:image" content="{SITE}docs/banner.jpg">
<link rel="icon" href="data:,">
{alternates}
<style>
{CSS}</style>
</head>
<body>
<header><div class="in">
<h1>{t["title"]}</h1>
<p>{intro}</p>
<nav aria-label="Language">
{nav}
</nav>
</div></header>
<main class="in">
{films}
<footer>{t["footer"]} <a href="{readme}">{t["get"]}</a></footer>
</main>
<script>
// one film at a time, so the sound never overlaps; keep the chosen film when switching language
const films = [...document.querySelectorAll("video")];
films.forEach(v => v.addEventListener("play", () => films.forEach(o => o !== v && o.pause())));
document.querySelectorAll("nav a").forEach(a => a.addEventListener("click", () => {{ a.hash = location.hash; }}));
</script>
</body>
</html>
"""
