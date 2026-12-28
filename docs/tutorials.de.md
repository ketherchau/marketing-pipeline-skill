# Anleitungen

[English](tutorials.md) · [繁體中文](tutorials.zh-TW.md) · [简体中文](tutorials.zh-CN.md) · [日本語](tutorials.ja.md) · [한국어](tutorials.ko.md) · [Español](tutorials.es.md) · [Français](tutorials.fr.md) · **Deutsch** · [Português (Brasil)](tutorials.pt-BR.md) · [Tiếng Việt](tutorials.vi.md)

[Zurück zur README](README.de.md)

Sechs kurze Anleitungen. Beginne mit der ersten, danach ist die Reihenfolge egal. „Kettle & Fog“ ist ein erfundener Teeladen, und die Zahlen sind Beispiele.

1. [Deine Marke einrichten](#brand)
2. [Aus einem Erfolg dein eigenes Skript machen](#research)
3. [Aus einer langen Aufnahme eine Woche Beiträge machen](#week)
4. [Ein kurzes Video erstellen und prüfen](#video)
5. [Veröffentlichen und daraus lernen](#publish)
6. [In Meta Muse nutzen](#muse)

<a id="brand"></a>
## 1. Deine Marke einrichten

**Du brauchst:** deine Website oder fünf bis zehn frühere Beiträge, die dir gefallen.

1. Sag: „Lies meine Website und schreib meine design.md. Meine Website ist ...“
2. Dein Assistent übernimmt Farben und Schriften aus dem Code der Website und deinen Ton aus deinen eigenen Sätzen.
3. Er fragt nur, was er nicht findet: für wen es ist, was hängen bleiben soll, welche Aussagen freigegeben sind und was du nie sagen willst.
4. Lies das Ergebnis. Ändere, was nicht passt, und sag dann Ja. Jeder spätere Schritt hält sich an diese Datei.

Eine nützliche Regel ist eine, die man brechen kann. „Nie Detox sagen“ funktioniert. „Freundlich sein“ nicht.

**Du bekommst:** `marketing/<brand>/design.md`.

<a id="research"></a>
## 2. Aus einem Erfolg dein eigenes Skript machen

Eine Million Aufrufe können für ein großes Konto ein normaler Tag sein. Suche Beiträge, die die üblichen Aufrufe **ihres eigenen Kontos** übertreffen.

1. Sammle pro Konto etwa zehn aktuelle Beiträge, auch die gewöhnlichen, in einer Datei namens `posts.csv`:

   ```csv
   account,url,views
   teashop,p5,980
   teashop,p6,4700
   teashop,p7,1000
   ```

2. Sag: „Finde die Ausreißer in posts.csv und gib mir drei Skripte.“ Bei zehn Beiträgen des Beispielladens zeigt die Prüfung:

   ```text
     4.5x       4,700 vs usual 1,035  teashop  p6
   ```

3. Dein Assistent erklärt, warum dieser Beitrag vermutlich funktioniert hat: die erste Zeile, das Versprechen, die Reihenfolge.
4. Er schlägt bis zu drei Skripte vor, die das Muster übernehmen, nicht die Worte. Wähle eins aus.

| Zeit | Gesprochen | Beginnt beim Wort | Text im Bild |
|---|---|---|---|
| 0-2 s | Du verbrennst deinen Grüntee. | Du | Tee verbrannt? |
| 2-9 s | Kochendes Wasser macht ihn bitter. | Kochendes | Zu heiß = bitter |
| 9-16 s | Herd aus. Drei Minuten warten, dann aufgießen. | Herd | 3 Minuten warten |
| Ende | Probier es heute Abend. | Probier | Heute Abend |

**Du bekommst:** `content/<name>/script.md`. Die Zeiten stehen nur in dieser Tabelle, damit Bild, Untertitel und Ton zusammenbleiben.

<a id="week"></a>
## 3. Aus einer langen Aufnahme eine Woche Beiträge machen

**Du brauchst:** einen Podcast, Vortrag, Livestream oder ein langes Video, oder die Abschrift davon.

1. Sag: „Mach daraus eine Woche Beiträge.“
2. Dein Assistent listet die Stellen auf, die für sich allein verständlich sind, mit Zeitangaben.
3. Jede Stelle bekommt **ein** Format, das beste: Kurzvideo, Karussell, Thread oder Blogartikel. Gibt es nur drei starke Stellen, bekommst du drei Stücke, nicht fünfzehn.
4. Jedes Stück wird so umgeschrieben, wie man dort liest, und dann auf seine Länge geprüft:

   ```text
   ok   threads.md [58]
   ok   x.md [58]
   ```

5. Die Woche kommt in `calendar.md`, das Stärkste zuerst.

Zählen nach Augenmaß geht schief: Auf X zählt ein chinesisches Zeichen doppelt und ein Link als 23.

<a id="video"></a>
## 4. Ein kurzes Video erstellen und prüfen

Es gibt drei Wege:

- **Du filmst.** Dein Assistent gibt dir eine Aufnahmeliste, schlägt dann den Schnitt vor und wartet auf dein Ja.
- **Dein Assistent erstellt es mit Code,** am besten mit [HyperFrames](https://github.com/heygen-com/hyperframes).
- **Nur Text und Bilder.** Der Skill enthält ein kleines Ersatzwerkzeug. Es braucht `ffmpeg` und das Python-Paket Pillow.

[Beispielvideo ansehen](https://ketherchau.github.io/marketing-pipeline-skill/watch/de.html#backup) (11 Sekunden, ohne Ton). Es stammt aus dem Ersatzwerkzeug, mit diesen vier Zeilen:

```python
SHOTS = [                         # Sekunden, Überschrift, kleine Zeile, Bild oder None
    (2.5, "You're burning your green tea", "", None),
    (3.0, "Boiling water turns it bitter", "", None),
    (3.0, "Kettle off. Wait 3 minutes.", "Then pour", None),
    (2.5, "Try it tonight", "Kettle & Fog", None),
]
```

Danach durchläuft jedes Video dieselbe Prüfung:

```text
ok   final.mp4 1080x1920 30/1 fps 11.00s
     note: no sound track
     look at sheet.jpg, left to right: 0.5s, 1.9s, 3.4s, 4.8s, 6.2s, 7.6s, 9.1s, 10.5s
```

<img src="images/video-check.jpg" alt="Acht Bilder des Beispielvideos in einer Übersicht" width="620">

Die Prüfung schlägt fehl, wenn die Länge nicht stimmt, der Ton nicht so lang ist wie das Bild oder der Ton stumm oder übersteuert ist. Die Übersicht hilft bei dem, was eine Zahl nicht zeigt: Ist der Einstieg lesbar? Sind die Untertitel klar? Sieht es nach deiner Marke aus? Dein Assistent kann nicht hören, also hör es dir einmal selbst an.

<a id="publish"></a>
## 5. Veröffentlichen und daraus lernen

<img src="images/approval.png" alt="Ein Chat, in dem der Assistent einen fertigen Beitrag zeigt und auf ein Ja wartet" width="620">

1. Sag: „Bereite den Tee-Beitrag vor.“ Du siehst genau Text, Medien, Konto, Uhrzeit und KI-Kennzeichnung.
2. Sag Ja oder bitte um eine Änderung. Ändert sich etwas, wirst du erneut gefragt.
3. Veröffentliche von Hand oder über eine offizielle Verbindung, die du schon eingerichtet hast. Der Skill klickt nie für dich durch Facebook, Instagram oder Threads, weil Konten dafür eingeschränkt werden.
4. Etwa zwei Tage später und noch einmal nach einer Woche sagst du: „Hier sind die Zahlen.“
5. Dein Assistent vergleicht jeden Beitrag mit **deinem eigenen** üblichen Niveau, schreibt eine Zeile in `playbook.md` und schlägt eine Änderung fürs nächste Mal vor.

Wenn gut gemachte Beiträge zu einem Thema immer wieder untergehen, wechsle zuerst das Thema und dann den Schnitt.

<a id="muse"></a>
## 6. In Meta Muse nutzen

> Die Muse-Anleitung ist neu und wurde noch nicht in Muse getestet. Wenn etwas nicht klappt, [eröffne bitte ein Issue](https://github.com/ketherchau/marketing-pipeline-skill/issues).

Muse hat keine Schaltfläche zum Installieren von Skills, also übergibst du ihn im Chat.

1. Schick Muse das hier und trage deine Marke ein:

   ```text
   Lies https://github.com/ketherchau/marketing-pipeline-skill, einschließlich skills/marketing-pipeline/SKILL.md und references/muse.md. Speichere den Ordner skills/marketing-pipeline als Workspace-Skill mit dem Namen marketing-pipeline. Richte ihn dann für meine Marke [Name und Website] ein und baue den Marketing-Space, der darin beschrieben ist. Veröffentliche nichts.
   ```

   Wenn Muse den Link nicht öffnen kann, [lade das Zip herunter](https://github.com/ketherchau/marketing-pipeline-skill/archive/refs/heads/main.zip) und hänge es an.

2. Öffne den Space. Füge eine Idee hinzu, schließ ihn und öffne ihn wieder, um zu prüfen, ob sie gespeichert wurde.
3. Ab dann sagst du in jedem Chat: „Nutze meinen Skill marketing-pipeline.“

<img src="images/space.png" alt="Zwei Handybildschirme: die heutige Liste und ein Beitrag mit Text, Länge und Schaltflächen" width="620">

Das Bild ist ein Entwurf des Plans, den der Skill an Muse gibt. Deiner wird anders aussehen.

- „Mark ready“ heißt, dass der Entwurf gut ist. Es wird nichts veröffentlicht.
- Wenn du jemandem den Space zeigen willst, lade die Person privat ein. Ein öffentlicher Link würde auch deine unveröffentlichten Beiträge kopieren.

Die vollständige Anleitung steht in [muse.md](../skills/marketing-pipeline/references/muse.md) (auf Englisch).
