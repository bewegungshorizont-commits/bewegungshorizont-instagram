# Content-Maschine Bewegungshorizont

Wöchentlicher Ablauf, der aus neuen Artikeln der Deutschen Zeitschrift für Sportmedizin (DZSM, https://www.zeitschrift-sportmedizin.de/) Instagram-Karussells im Bewegungshorizont-Layout baut und sie als **Entwurf** in Metricool ablegt. Ste prüft jeden Entwurf und plant ihn selbst ein. Nichts wird ohne seine Freigabe veröffentlicht.

## Feste Eckdaten

- Metricool-Marke: „Bewegungshorizont“, blogId `9040926`, Zeitzone `Europe/Berlin`, Netzwerke Instagram und Facebook.
- Rhythmus: dienstags und freitags, 18:00 Uhr. Höchstens **2 neue Karussells pro Woche** (Free-Tarif: 20 veröffentlichte Beiträge im Monat, jedes Netzwerk zählt einzeln).
- Die Serie 01–36 ist bis 07.05.2027 fest eingeplant. Diese Beiträge nie ändern, außer Ste verlangt es.
- Neue Beiträge nummerieren ab 37 fortlaufend (`posts/37`, `machine/specs/37.json`). Kicker auf dem Cover: `Wissen  /  Nr. 37` (Standard, wenn `kicker` fehlt).
- Bildlinks immer an einen Commit binden: `https://raw.githubusercontent.com/bewegungshorizont-commits/bewegungshorizont-instagram/<COMMIT-SHA>/posts/NN/1.png` … `7.png`. Metricool kopiert die Bilder beim Anlegen auf den eigenen Server.

## Ablauf

1. **Repository holen.** `add_repo` für `bewegungshorizont-commits/bewegungshorizont-instagram` mit Schreibzugriff, klonen, diese Datei lesen.
2. **Themen finden.** Startseite der DZSM lesen („Neueste Beiträge“ und folgende Artikel). Alles, was in `machine/themen.csv` schon steht, ist verbraucht. Geeignet sind Themen für Erwachsene ab etwa 40, Reha, Prävention, Krafttraining, Alltag, Schmerz, Ernährung rund ums Training. Ungeeignet: reine Labor- oder Spitzensportthemen, Themen der letzten 8 Wochen ein zweites Mal, Inhalte, die nur mit Arzneimittel-Empfehlungen funktionieren. Gibt es keinen passenden neuen Artikel, nichts bauen und das melden.
3. **Fakten prüfen.** DZSM-Artikel vollständig lesen. Originalstudie über DOI oder PubMed suchen und die Kernzahlen gegenprüfen: Teilnehmerzahl, Dauer, Design (RCT, Beobachtung, Übersicht), Effekt. Beobachtungsstudien nur als Zusammenhang formulieren (`"obs": true`). Was nicht prüfbar war, in `pruefung` notieren.
4. **Texte schreiben** (Regeln unten) und `machine/specs/NN.json` anlegen.
5. **Illustration zeichnen.** `machine/scenes/_beispiel.py` nach `machine/scenes/NN.py` kopieren und eine eigene Szene bauen (Stilregeln unten). In der Spezifikation `"scene_file": "scenes/NN.py"`.
6. **Rendern.** `python3 machine/render_post.py /tmp/render machine/specs/NN.json`. `_report.json` muss leer sein. Jede der 7 PNGs mit dem Read-Werkzeug ansehen. Bei Überlauf Text kürzen, nie die Schrift verkleinern.
7. **Ablegen.** PNGs nach `posts/NN/1.png` … `7.png`, Caption nach `posts/NN/caption.txt`, committen, pushen, Commit-SHA merken.
8. **Termin bestimmen.** Letztes Datum in `machine/themen.csv` nehmen, nächsten freien Dienstag oder Freitag danach wählen. Mit `getScheduledPosts` (Zeitraum höchstens 2 Monate je Abfrage) prüfen, dass der Termin frei ist.
9. **Metricool-Entwurf anlegen** mit `createScheduledPost` (Vorlage unten), `draft: true`.
10. **Themenliste fortschreiben.** Zeile in `machine/themen.csv` ergänzen (Status `Entwurf`), committen, pushen.
11. **Melden.** Kurze Zusammenfassung an Ste: Titel, geplanter Termin, Link in den Metricool-Planer, Prüfstatus, offene Punkte. Hinweis: „Entwurf in Metricool öffnen, prüfen und auf Planen tippen.“

## Spezifikation (`machine/specs/NN.json`)

```json
{
 "n": 37,
 "cat": "Schmerz & Bewegung",
 "cover": "Frage, die der Beitrag beantwortet?",
 "slides": [
  ["Kurze Antwort.", "1–2 Sätze, die die Coverfrage beantworten."],
  ["12 Studien, 840 Menschen", "Was untersucht und gemessen wurde."],
  ["Der zweite Blick", "Ergebnis genauer, mit Einschränkung oder Vergleich."],
  ["Was die Studie nicht zeigt", "Grenzen: Größe, Design, Messmethode, Übertragbarkeit."],
  ["Dein nächster Schritt.", "Konkreter, sicherer Rat für den Alltag."]
 ],
 "var": "A",
 "obs": false,
 "src": "Autor et al. 2026, Journal; DZSM",
 "scene_file": "scenes/37.py",
 "caption": "…",
 "pruefung": "Originalstudie geprüft (DOI …)"
}
```

- `slides[1]` ist die Datenslide: Überschrift mit Zahl (sonst fällt das Label weg).
- `var`: `A` = Abschluss „Betreutes Training und Prävention in Grünberg.“, `B` = „Wissen teilen. Gesundheit verstehen.“ (B für medizinische Themen, A für Trainingsthemen).
- `src`: Quellen mit „; “ trennen, kurze Form „Autor et al. Jahr, Journal“.
- Beispiele für alle Felder: `machine/specs/02.json` bis `36.json` (dort mit `scene` statt `scene_file`).

## Textregeln

- Sie-Form nie, immer Du. Kurze Sätze, Alltagssprache, keine Fachwörter ohne Erklärung.
- Coverfrage: so, wie Leute sie stellen würden. Höchstens 4 Zeilen auf dem Cover; die Antwort gehört nicht aufs Cover.
- Überschriften auf Slide 2–6: höchstens 3 Zeilen, Text in der Box höchstens etwa 170 Zeichen.
- Keine Heilversprechen, kein „deutlich“, „signifikant“, „Durchbruch“ ohne Zahl. Effekte mit Zahlen und Kontext.
- Beobachtung ist kein Beweis: „hängt zusammen mit“, „ging einher mit“.
- Medizinische Themen: Warnzeichen und „ärztlich abklären“ nennen; bei Notfällen 112.
- Zahlen deutsch: 1.348, 0,9 kg, 50 Prozent.

## Caption (höchstens 2.200 Zeichen)

```
COVERFRAGE IN GROSSBUCHSTABEN

3–5 Sätze, locker erzählt, mit Alltagsbild. Kernaussage, Einschränkung, Frage an die Leser am Ende.

Bewegungshorizont in Grünberg: betreutes Training, Prävention und verständliche Informationen. Mehr über den Link in der Bio.
(bei var B: Bewegungshorizont in Grünberg: Wir machen Trainings- und Gesundheitswissen verständlich. Mehr über den Link in der Bio.)

#Bewegungshorizont #Thema1 #Thema2 #Grünberg #Mittelhessen

WISSENSCHAFTLICHE QUELLEN
Autor et al. Jahr, Journal
DZSM: https://www.zeitschrift-sportmedizin.de/…
```

Genau 5 Hashtags. Links in Captions sind auf Instagram nicht klickbar, deshalb „Link in der Bio“.

## Illustration (Stil des Trainingsmythen-Quartetts)

- Nur Gegenstände, keine Menschen oder Körper. 1–3 Objekte, die das Thema sofort erkennbar machen.
- Anthrazit `#333D32` als Kontur (Strichstärke 6), Füllung weiß, Rot `#CC0040` als einziger Akzent, sparsam.
- Alles steht auf der Bodenlinie `GY` (372). Zeichenfläche 928 × 400.
- Bausteine aus `machine/ill.py`: `P`, `L`, `C`, `E`, `RR`, `T`, `G`, `sneaker`, `dumbbell`, `flag`, `stairs`, `steam`, `cup`; Beispiele in `ill.S` (Szenen 1–36).
- Nach dem Rendern das Cover ansehen: nichts abgeschnitten, nichts schwebt, Rot nur an einer Stelle.

## Metricool-Vorlage

`createScheduledPost` mit `blogId` `9040926`, `date` im Format `2027-05-11T18:00:00+02:00` (Sommerzeit +02:00, Winterzeit +01:00) und `info`:

```json
{"autoPublish": true, "draft": true, "descendants": [], "firstCommentText": "", "hasNotReadNotes": false,
 "media": ["https://raw.githubusercontent.com/bewegungshorizont-commits/bewegungshorizont-instagram/<SHA>/posts/37/1.png", "… bis 7.png"],
 "mediaAltText": [], "providers": [{"network": "instagram"}, {"network": "facebook"}],
 "publicationDate": {"dateTime": "2027-05-11T18:00:00", "timezone": "Europe/Berlin"},
 "shortener": false, "text": "<Caption>", "instagramData": {"type": "POST"}, "facebookData": {"type": "POST"}}
```

## Technik

- Renderer braucht Python mit `playwright` und Chrome (`/usr/bin/google-chrome`). Fehlt `playwright`: `pip install playwright --break-system-packages`.
- Schriften (Inter, Inter Display) liegen in `machine/fonts` und werden bei Bedarf automatisch installiert.
- Logos: `machine/assets/logo-positiv.png` (helle Slides), `logo-negativ.png` (dunkle Slides, offizielle weiße Fassung).
