# Content-Maschine Bewegungshorizont

Wöchentlicher Ablauf, der aus zwei Quellen Instagram-Karussells im Bewegungshorizont-Layout baut – aus neuen Artikeln der Deutschen Zeitschrift für Sportmedizin (DZSM, https://www.zeitschrift-sportmedizin.de/) und aus Stes Buchmanuskript „Vorsicht, Sie könnten stärker werden“ (privates Repository) – und sie als **Entwurf** in Metricool ablegt. Ste prüft jeden Entwurf und plant ihn selbst ein. Nichts wird ohne seine Freigabe veröffentlicht.

## Feste Eckdaten

- Metricool-Marke: „Bewegungshorizont“, blogId `9040926`, Zeitzone `Europe/Berlin`, Netzwerke Instagram und Facebook.
- Rhythmus: dienstags und freitags, 18:00 Uhr. **Dienstag = Buch, Freitag = DZSM.** Pro Lauf höchstens 2 neue Karussells. Metricool-Tarif Starter: kein Monatslimit für Beiträge (Fair Use).
- Buch-Karussells können auch in Chargen entstehen, wenn Ste das im Chat anstößt (Nr. 41–51: Dienstage 25.05.–03.08.2027). Die Freitage bleiben dann für die DZSM frei.
- Die Serie 01–36 ist bis 07.05.2027 fest eingeplant. Diese Beiträge nie ändern, außer Ste verlangt es.
- Neue Beiträge nummerieren ab 37 fortlaufend (`posts/37`, `machine/specs/37.json`). Die Nummer erscheint nicht auf den Slides; das Cover hat keine Zählzeile.
- Bildlinks immer an einen Commit binden: `https://raw.githubusercontent.com/bewegungshorizont-commits/bewegungshorizont-instagram/<COMMIT-SHA>/posts/NN/1.png` … `7.png`. Metricool kopiert die Bilder beim Anlegen auf den eigenen Server.

## Ablauf

1. **Repositories holen.** `add_repo` für `bewegungshorizont-commits/bewegungshorizont-instagram` mit Schreibzugriff, klonen, diese Datei lesen. Außerdem `bewegungshorizont-commits/bewegungshorizont-buch` (privat, nur lesen) anhängen und klonen. Klappt das nicht, nur mit der DZSM arbeiten und das in der Meldung sagen.
2. **Quellen mischen.** Pro Lauf ein Karussell aus der DZSM (Freitag) und eines aus dem Buch (Dienstag). Gibt es keinen passenden neuen DZSM-Artikel, zwei aus dem Buch. Ist das Buch-Repository nicht erreichbar, nur das DZSM-Karussell bauen und das melden. Buchregeln siehe Abschnitt „Quelle Buch“.
3. **DZSM-Themen finden.** Startseite der DZSM lesen („Neueste Beiträge“ und folgende Artikel). Alles, was in `machine/themen.csv` schon steht, ist verbraucht, auch inhaltlich gleiche Themen aus der anderen Quelle (auch Zeilen mit Status `Kampagne`, `Vorrat` oder `verworfen`). Geeignet sind Themen für Erwachsene ab etwa 40, Reha, Prävention, Krafttraining, Alltag, Schmerz, Ernährung rund ums Training. Ungeeignet: reine Labor- oder Spitzensportthemen, Themen der letzten 8 Wochen ein zweites Mal, Inhalte, die nur mit Arzneimittel-Empfehlungen funktionieren. Gibt es keinen passenden neuen Artikel, stattdessen einen weiteren Buch-Eintrag nehmen.
4. **Fakten prüfen.** Bei Buch-Themen gilt der Eintrag; Zahlen, die nicht im Eintrag stehen, an der genannten Quelle prüfen. Bei DZSM-Themen den Artikel vollständig lesen. Originalstudie über DOI oder PubMed suchen und die Kernzahlen gegenprüfen: Teilnehmerzahl, Dauer, Design (RCT, Beobachtung, Übersicht), Effekt. Beobachtungsstudien nur als Zusammenhang formulieren (`"obs": true`). Was nicht prüfbar war, in `pruefung` notieren.
5. **Texte schreiben** (Regeln unten) und `machine/specs/NN.json` anlegen.
6. **Illustration zeichnen.** `machine/scenes/_beispiel.py` nach `machine/scenes/NN.py` kopieren und eine eigene Szene bauen (Stilregeln unten). In der Spezifikation `"scene_file": "scenes/NN.py"`.
7. **Rendern.** `python3 machine/render_post.py /tmp/render machine/specs/NN.json`. `_report.json` muss leer sein. Jede der 7 PNGs mit dem Read-Werkzeug ansehen. Bei Überlauf Text kürzen, nie die Schrift verkleinern.
8. **Ablegen.** PNGs nach `posts/NN/1.png` … `7.png`, Caption nach `posts/NN/caption.txt`, committen, pushen, Commit-SHA merken.
9. **Termin bestimmen.** Nur Zeilen mit Status `eingeplant` oder `Entwurf` in `machine/themen.csv` zählen (`Kampagne` postet Ste selbst, `Vorrat` sind fertige Karussells ohne Termin, `verworfen` wurde nicht gebaut). DZSM-Karussell: spätesten Freitag dieser Zeilen nehmen und den nächsten freien Freitag danach wählen. Buch-Karussell: ebenso mit Dienstagen. Ersetzt ein Buch-Karussell das fehlende DZSM-Karussell, bekommt es den Freitag. Mit `getScheduledPosts` (Zeitraum höchstens 2 Monate je Abfrage) prüfen, dass der Termin frei ist.
10. **Metricool-Entwurf anlegen** mit `createScheduledPost` (Vorlage unten), `draft: true`.
11. **Themenliste fortschreiben.** Zeile in `machine/themen.csv` ergänzen (Spalte Quelle: DZSM-URL oder `Buch NNN`, Status `Entwurf`), committen, pushen.
12. **Melden.** Kurze Zusammenfassung an Ste: Titel, geplanter Termin, Link in den Metricool-Planer, Prüfstatus, offene Punkte. Hinweis: „Entwurf in Metricool öffnen, prüfen und auf Planen tippen.“

## Quelle Buch

Das private Repository `bewegungshorizont-buch` enthält die 103 Einträge des Buchmanuskripts als `buch_eintraege.json` und `eintraege/NNN.md`. Jeder Eintrag hat Prüfsatz, „Warum man ihn glaubt“, wahren Kern, „Wo die Aussage kippt“, Wissenschaft, Urteil, Praxis, Grenzen und Quellen.

- **Vertraulich:** Das Buch ist noch nicht erschienen. Keine Buchtexte, keine JSON-Auszüge, keine Zitate ins öffentliche Repository kopieren. Ins öffentliche Repository kommen nur die fertigen Slides, die Caption, die Spezifikation und in `themen.csv` die Angabe `Buch NNN`.
- **Kein Buchhinweis** auf Slides oder in der Caption, solange Ste das nicht freigibt.
- **Auswahl:** nächster unverwendeter Eintrag, der zur Zielgruppe passt und sich nicht mit einem Thema in `themen.csv` überschneidet. Einträge 103 (Wissenschaftstheorie) und reine Gegenprüfsätze nur, wenn sie allein verständlich sind. Abwechseln zwischen den Buchteilen.
- **Inhalt:** Das Urteil des Buchs gilt. Nichts schreiben, was dem Eintrag widerspricht. Zahlen nur, wenn sie im Eintrag stehen oder in der dort genannten Quelle nachgeprüft sind. Buchtext nicht wörtlich übernehmen, sondern in die Karussell-Sprache übersetzen.
- **Zuordnung zu den Slides:**
  - Cover: der Prüfsatz als Frage, wie Leute sie stellen („Schützt Schonung?“).
  - Slide 2 (Die kurze Antwort): Überschrift = Urteil als Wort („Halbwahrheit.“, „Irrtum.“, „Kommt darauf an.“, „Weitgehend richtig.“, „Noch offen.“), Box = Kern des Urteilstexts.
  - Slide 3 (Was die Daten zeigen): stärkster Beleg aus „Was die Wissenschaft heute sagt“, möglichst mit Zahl oder Leitlinie.
  - Slide 4 (Genauer hinsehen): der wahre Kern.
  - Slide 5 (Wichtige Einordnung): wo die Aussage kippt oder die wichtigste Grenze.
  - Slide 6 (Für deinen Alltag): ein konkreter Punkt aus „Was heißt das fürs Training?“.
- **Quellen:** `src` mit 1–3 tragenden Quellen des Eintrags in Kurzform (Leitlinie oder Übersichtsarbeit zuerst). In der Caption unter „WISSENSCHAFTLICHE QUELLEN“ die vollständigen Zitate dieser Quellen, keine DZSM-Zeile.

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
