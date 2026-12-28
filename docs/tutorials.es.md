# Tutoriales

[English](tutorials.md) · [繁體中文](tutorials.zh-TW.md) · [简体中文](tutorials.zh-CN.md) · [日本語](tutorials.ja.md) · [한국어](tutorials.ko.md) · **Español** · [Français](tutorials.fr.md) · [Deutsch](tutorials.de.md) · [Português (Brasil)](tutorials.pt-BR.md) · [Tiếng Việt](tutorials.vi.md)

[Volver al README](README.es.md)

Seis guías cortas. Haz primero la número uno; después, sigue el orden que quieras. «Kettle & Fog» es una tienda de té inventada y sus cifras son de ejemplo.

1. [Define tu marca](#brand)
2. [Convierte un éxito en tu propio guion](#research)
3. [Convierte una grabación larga en una semana de publicaciones](#week)
4. [Crea un vídeo corto y revísalo](#video)
5. [Publica y aprende del resultado](#publish)
6. [Úsala en Meta Muse](#muse)

<a id="brand"></a>
## 1. Define tu marca

**Necesitas:** tu web, o entre cinco y diez publicaciones tuyas que te gusten.

1. Di: «Lee mi web y escribe mi design.md. Mi web es...».
2. Tu asistente toma los colores y las fuentes del código de la web, y tu voz de tus propias frases.
3. Solo pregunta lo que no encuentra: a quién te diriges, qué es lo único que deben recordar, qué afirmaciones están aprobadas y qué no quieres decir nunca.
4. Lee el resultado. Cambia lo que no te convenza y di que sí. Todas las etapas posteriores siguen este archivo.

Una regla útil es una que se puede incumplir. «Nunca digas detox» sirve. «Sé cercano» no.

**Obtienes:** `marketing/<brand>/design.md`.

<a id="research"></a>
## 2. Convierte un éxito en tu propio guion

El millón de visitas de una cuenta grande puede ser un día normal. Busca publicaciones que superen lo habitual **en su propia cuenta**.

1. Reúne unas diez publicaciones recientes por cuenta, también las normales, en un archivo llamado `posts.csv`:

   ```csv
   account,url,views
   teashop,p5,980
   teashop,p6,4700
   teashop,p7,1000
   ```

2. Di: «Busca en posts.csv las publicaciones que destacan y dame tres guiones». Con diez publicaciones de la tienda de ejemplo, la comprobación muestra:

   ```text
     4.5x       4,700 vs usual 1,035  teashop  p6
   ```

3. Tu asistente explica por qué es probable que funcionara: su primera línea, su promesa, su orden.
4. Propone hasta tres guiones que toman el patrón, no las palabras. Elige uno.

| Tiempo | Se dice | Empieza en la palabra | Texto en pantalla |
|---|---|---|---|
| 0-2 s | Estás quemando tu té verde. | Estás | ¿Quemas tu té? |
| 2-9 s | El agua hirviendo lo amarga. | El | Muy caliente = amargo |
| 9-16 s | Apaga el fuego. Espera tres minutos y sirve. | Apaga | Espera 3 minutos |
| final | Pruébalo esta noche. | Pruébalo | Esta noche |

**Obtienes:** `content/<name>/script.md`. Los tiempos solo están en esta tabla, así que imagen, subtítulos y sonido van siempre juntos.

<a id="week"></a>
## 3. Convierte una grabación larga en una semana de publicaciones

**Necesitas:** un pódcast, una charla, un directo o un vídeo largo, o su transcripción.

1. Di: «Convierte esto en una semana de publicaciones».
2. Tu asistente enumera los momentos que se entienden por sí solos, con sus tiempos.
3. Cada momento recibe **un** solo formato, el mejor: vídeo corto, carrusel, hilo o entrada de blog. Si solo hay tres momentos buenos, obtienes tres piezas, no quince.
4. Cada pieza se reescribe según cómo se lee en ese lugar, y después se comprueba su longitud:

   ```text
   ok   threads.md [58]
   ok   x.md [58]
   ```

5. La semana se guarda en `calendar.md`, empezando por lo más fuerte.

Contar a ojo falla: en X, un carácter chino cuenta como dos y un enlace como 23.

<a id="video"></a>
## 4. Crea un vídeo corto y revísalo

Hay tres formas:

- **Grabas tú.** Tu asistente te da una lista de planos, propone el montaje y espera tu sí.
- **Tu asistente lo crea con código,** mejor con [HyperFrames](https://github.com/heygen-com/hyperframes).
- **Solo texto e imágenes.** La skill incluye una pequeña herramienta de reserva. Necesita `ffmpeg` y el paquete de Python Pillow.

[Mira el vídeo de ejemplo](https://ketherchau.github.io/marketing-pipeline-skill/watch/es.html#backup) (11 segundos, sin sonido). Salió de la herramienta de reserva con estas cuatro líneas:

```python
SHOTS = [                         # segundos, titular, línea pequeña, imagen o None
    (2.5, "You're burning your green tea", "", None),
    (3.0, "Boiling water turns it bitter", "", None),
    (3.0, "Kettle off. Wait 3 minutes.", "Then pour", None),
    (2.5, "Try it tonight", "Kettle & Fog", None),
]
```

Después, todos los vídeos pasan la misma revisión:

```text
ok   final.mp4 1080x1920 30/1 fps 11.00s
     note: no sound track
     look at sheet.jpg, left to right: 0.5s, 1.9s, 3.4s, 4.8s, 6.2s, 7.6s, 9.1s, 10.5s
```

<img src="images/video-check.jpg" alt="Ocho fotogramas del vídeo de ejemplo en una imagen" width="620">

La revisión falla si la duración es incorrecta, si el sonido no dura lo mismo que la imagen, o si el audio está en silencio o saturado. La imagen única sirve para juzgar lo que un número no dice: ¿se lee el gancho?, ¿están claros los subtítulos?, ¿parece de tu marca? Tu asistente no oye, así que escúchalo tú una vez.

<a id="publish"></a>
## 5. Publica y aprende del resultado

<img src="images/approval.png" alt="Un chat donde el asistente muestra una publicación terminada y espera un sí" width="620">

1. Di: «Prepara la publicación del té». Verás el texto exacto, el archivo, la cuenta, la hora y la etiqueta de IA.
2. Di que sí o pide un cambio. Si algo cambia, te vuelve a preguntar.
3. Publícala a mano o con una conexión oficial que ya tengas configurada. La skill nunca hace clics por ti en Facebook, Instagram o Threads, porque las cuentas pueden quedar restringidas por eso.
4. Unos dos días después, y otra vez al cabo de una semana, di: «Estos son los datos».
5. Tu asistente compara cada publicación con lo habitual **en tu cuenta**, escribe una línea en `playbook.md` y propone un cambio para la próxima.

Si las publicaciones bien hechas sobre un tema siguen sin funcionar, cambia el tema antes que el montaje.

<a id="muse"></a>
## 6. Úsala en Meta Muse

> La guía de Muse es nueva y aún no se ha probado dentro de Muse. Si algo no funciona, [abre una incidencia](https://github.com/ketherchau/marketing-pipeline-skill/issues).

Muse no tiene un botón para instalar skills, así que se la entregas en el chat.

1. Envía esto a Muse con los datos de tu marca:

   ```text
   Lee https://github.com/ketherchau/marketing-pipeline-skill, incluidos skills/marketing-pipeline/SKILL.md y references/muse.md. Guarda la carpeta skills/marketing-pipeline como una skill del espacio de trabajo llamada marketing-pipeline. Después configúrala para mi marca, [nombre y web], y crea el Space de marketing que describe. No publiques nada.
   ```

   Si Muse no puede abrir el enlace, [descarga el zip](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) y adjúntalo.

2. Abre el Space. Añade una idea, ciérralo y vuelve a abrirlo para comprobar que se guardó.
3. A partir de entonces, di «usa mi skill marketing-pipeline» en cualquier chat.

<img src="images/space.png" alt="Dos pantallas de móvil: la lista de hoy y una publicación con su texto, longitud y botones" width="620">

Esta imagen es un boceto del plan que la skill le da a Muse. El tuyo será distinto.

- «Mark ready» significa que el borrador está bien. No publica nada.
- Para enseñar el Space a alguien, invítalo en privado. Un enlace público también copiaría tus publicaciones sin publicar.

La guía completa está en [muse.md](../skills/marketing-pipeline/references/muse.md) (en inglés).
