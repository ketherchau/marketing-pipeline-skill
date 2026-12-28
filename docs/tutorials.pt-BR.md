# Tutoriais

[English](tutorials.md) · [繁體中文](tutorials.zh-TW.md) · [简体中文](tutorials.zh-CN.md) · [日本語](tutorials.ja.md) · [한국어](tutorials.ko.md) · [Español](tutorials.es.md) · [Français](tutorials.fr.md) · [Deutsch](tutorials.de.md) · **Português (Brasil)** · [Tiếng Việt](tutorials.vi.md)

[Voltar ao README](README.pt-BR.md)

Seis guias curtos. Faça o primeiro antes; depois, siga a ordem que quiser. "Kettle & Fog" é uma loja de chá fictícia, e os números são exemplos.

1. [Defina sua marca](#brand)
2. [Transforme um sucesso no seu próprio roteiro](#research)
3. [Transforme uma gravação longa em uma semana de posts](#week)
4. [Crie um vídeo curto e confira](#video)
5. [Publique e aprenda com o resultado](#publish)
6. [Use no Meta Muse](#muse)

<a id="brand"></a>
## 1. Defina sua marca

**Você precisa de:** seu site, ou de cinco a dez posts antigos de que você gosta.

1. Diga: "Leia meu site e escreva meu design.md. Meu site é ..."
2. O assistente tira as cores e as fontes do código do site, e o seu tom das suas próprias frases.
3. Ele só pergunta o que não encontra: para quem é, a única coisa a ser lembrada, quais afirmações estão aprovadas e o que você nunca quer dizer.
4. Leia o resultado. Mude o que parecer errado e diga sim. Todas as etapas seguintes obedecem a esse arquivo.

Uma regra útil é uma que pode ser quebrada. "Nunca diga detox" funciona. "Seja simpático" não.

**Você recebe:** `marketing/<brand>/design.md`.

<a id="research"></a>
## 2. Transforme um sucesso no seu próprio roteiro

Um milhão de visualizações em uma conta grande pode ser um dia comum. Procure posts que superem o normal **da própria conta**.

1. Junte uns dez posts recentes por conta, inclusive os comuns, em um arquivo chamado `posts.csv`:

   ```csv
   account,url,views
   teashop,p5,980
   teashop,p6,4700
   teashop,p7,1000
   ```

2. Diga: "Encontre os posts fora da curva em posts.csv e me dê três roteiros." Com dez posts da loja de exemplo, a verificação mostra:

   ```text
     4.5x       4,700 vs usual 1,035  teashop  p6
   ```

3. O assistente explica por que aquele post provavelmente funcionou: a primeira linha, a promessa, a ordem.
4. Ele sugere até três roteiros que usam o padrão, não as palavras. Escolha um.

| Tempo | Fala | Começa na palavra | Texto na tela |
|---|---|---|---|
| 0-2 s | Você está queimando seu chá verde. | Você | Queimando o chá? |
| 2-9 s | Água fervendo deixa o chá amargo. | Água | Quente demais = amargo |
| 9-16 s | Desligue o fogo. Espere três minutos e sirva. | Desligue | Espere 3 minutos |
| fim | Teste hoje à noite. | Teste | Hoje à noite |

**Você recebe:** `content/<name>/script.md`. Os tempos ficam só nesta tabela, então imagem, legenda e som continuam juntos.

<a id="week"></a>
## 3. Transforme uma gravação longa em uma semana de posts

**Você precisa de:** um podcast, palestra, live ou vídeo longo, ou a transcrição.

1. Diga: "Transforme isto em uma semana de posts."
2. O assistente lista os momentos que fazem sentido sozinhos, com os tempos.
3. Cada momento recebe **um** só formato, o melhor: vídeo curto, carrossel, thread ou post de blog. Se só três momentos forem fortes, você recebe três peças, não quinze.
4. Cada peça é reescrita para o jeito como as pessoas leem naquele lugar, e depois o tamanho é conferido:

   ```text
   ok   threads.md [58]
   ok   x.md [58]
   ```

5. A semana vai para `calendar.md`, com o mais forte primeiro.

Contar no olho dá errado: no X, um caractere chinês conta como dois e um link como 23.

<a id="video"></a>
## 4. Crie um vídeo curto e confira

Há três caminhos:

- **Você filma.** O assistente entrega uma lista de cenas, propõe a edição e espera o seu sim.
- **O assistente cria com código,** de preferência com o [HyperFrames](https://github.com/heygen-com/hyperframes).
- **Só texto e imagens.** A skill inclui uma pequena ferramenta reserva. Ela precisa do `ffmpeg` e do pacote Python Pillow.

[Assista ao vídeo de exemplo](https://ketherchau.github.io/marketing-pipeline-skill/watch/pt-BR.html#backup) (11 segundos, sem som). Ele saiu da ferramenta reserva com estas quatro linhas:

```python
SHOTS = [                         # segundos, título, linha menor, imagem ou None
    (2.5, "You're burning your green tea", "", None),
    (3.0, "Boiling water turns it bitter", "", None),
    (3.0, "Kettle off. Wait 3 minutes.", "Then pour", None),
    (2.5, "Try it tonight", "Kettle & Fog", None),
]
```

Depois, todo vídeo passa pela mesma verificação:

```text
ok   final.mp4 1080x1920 30/1 fps 11.00s
     note: no sound track
     look at sheet.jpg, left to right: 0.5s, 1.9s, 3.4s, 4.8s, 6.2s, 7.6s, 9.1s, 10.5s
```

<img src="images/video-check.jpg" alt="Oito quadros do vídeo de exemplo em uma imagem" width="620">

A verificação falha se a duração estiver errada, se o som não tiver a mesma duração da imagem, ou se o áudio estiver mudo ou estourado. A imagem única serve para julgar o que um número não mostra: dá para ler o gancho? As legendas estão claras? Parece a sua marca? O assistente não ouve, então escute você uma vez.

<a id="publish"></a>
## 5. Publique e aprenda com o resultado

<img src="images/approval.png" alt="Uma conversa em que o assistente mostra um post pronto e espera um sim" width="620">

1. Diga: "Prepare o post do chá." Você vê exatamente o texto, a mídia, a conta, o horário e a etiqueta de IA.
2. Diga sim ou peça uma mudança. Se algo mudar, você é consultado de novo.
3. Publique à mão ou por uma conexão oficial que você já configurou. A skill nunca clica por você no Facebook, Instagram ou Threads, porque contas são restringidas por isso.
4. Uns dois dias depois, e de novo após uma semana, diga: "Aqui estão os números."
5. O assistente compara cada post com o **seu próprio** normal, escreve uma linha em `playbook.md` e sugere uma coisa para mudar da próxima vez.

Se posts bem-feitos sobre um tema continuam sem resultado, mude o tema antes de mudar a edição.

<a id="muse"></a>
## 6. Use no Meta Muse

> O guia do Muse é novo e ainda não foi testado dentro do Muse. Se algo não funcionar, [abra uma issue](https://github.com/ketherchau/marketing-pipeline-skill/issues).

O Muse não tem botão para instalar skills, então você entrega a skill pelo chat.

1. Envie isto ao Muse, com os dados da sua marca:

   ```text
   Leia https://github.com/ketherchau/marketing-pipeline-skill, incluindo skills/marketing-pipeline/SKILL.md e references/muse.md. Salve a pasta skills/marketing-pipeline como uma skill do workspace chamada marketing-pipeline. Depois configure para a minha marca, [nome e site], e crie o Space de marketing que ela descreve. Não publique nada.
   ```

   Se o Muse não conseguir abrir o link, [baixe o zip](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) e anexe.

2. Abra o Space. Adicione uma ideia, feche e abra de novo para ver se ela foi salva.
3. Daí em diante, diga "use minha skill marketing-pipeline" em qualquer chat.

<img src="images/space.png" alt="Duas telas de celular: a lista de hoje e um post com texto, tamanho e botões" width="620">

Esta imagem é um esboço do plano que a skill entrega ao Muse. O seu vai ficar diferente.

- "Mark ready" significa que o rascunho está bom. Não publica nada.
- Para mostrar o Space a alguém, convide a pessoa em particular. Um link público também copiaria seus posts não publicados.

O guia completo está em [muse.md](../skills/marketing-pipeline/references/muse.md) (em inglês).
