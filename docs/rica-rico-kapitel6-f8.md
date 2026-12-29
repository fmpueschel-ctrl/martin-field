# Rica und Rico – Kapitel 6, Fassung 8

Stand: 29. Dezember 2026. Veröffentlichung vom Eigentümer ausdrücklich beauftragt: beide hochgeladenen Sprachfassungen auf derselben Hauptwebsite-Seite wie die BRIAN-Filme, ohne den geplanten Website-Umbau.

## Öffentlicher Ort

- Filmsektion: https://martin-field.org/philosophy.html#rica-rico-kapitel6
- GitHub-Sicherung: https://github.com/fmpueschel-ctrl/martin-field/releases/tag/rica-rico-kapitel6-fassung8
- Eigener Werkeintrag direkt nach BRIAN. Zwei Sprachfassungen desselben Kapitels 6, keine zwei unterschiedlichen Kapitel.
- Sichtbare Anzeige: „Fassung 8 · 09:56 Minuten · Full HD“. Fassung 8 ist durch die gelieferten Dateinamen und die Bezeichnung des Eigentümers ausgewiesen; kein inhaltlicher Vergleich mit früheren Fassungen vorgenommen.

## Originaldateien

Beide MP4s wurden bytegenau veröffentlicht, ohne Remux oder Neucodierung. Dauer 596,040 Sekunden, 1920 × 1080, 25 fps, H.264 High/yuv420p, AAC-LC 48 kHz Stereo. Faststart vorhanden. Keine separaten Untertitelstreams und keine eingebetteten Kapiteltracks geliefert; keine Zusatztracks erzeugt.

| Sprache | Datei | Bytes | SHA-256 |
|---|---|---:|---|
| Deutsch | Rica_und_Rico_Kapitel6_Fassung_8_Deutsch.mp4 | 463225165 | 8d87879b70f966cac5f74c86d0e4abac06f528e12f08c447542fcf996d56a9d3 |
| Englisch | Rica_und_Rico_Kapitel6_Fassung_8_Englisch.mp4 | 465825743 | 67041098602129cd187674f039886fc20b5461be51fc8ca24318d5d7e3828c8e |

Das Vorschaubild stammt aus dem deutschen Original bei 2 Sekunden und zeigt die Titelsequenz „Die zwei Nixkönner“. Nur dieser Einzelbild-Auszug wurde für die Website als JPEG gespeichert; die Filme blieben unverändert.

## Player und Prüfstand

Browser-nativer Player mit bewusster Sprachwahl, Startknopf, Zeitleiste, Lautstärke, Vollbild, `playsinline`, `preload="none"`, ohne Autoplay. Beim Sprachwechsel wird pausiert und die Position soweit möglich übernommen. Direkte MP4-Links einschließlich Dateigrößen und No-JavaScript-Ausweichmöglichkeit vorhanden. Das neue Skript ist auf `#rica-rico-kapitel6` und `data-rica-language` beschränkt; das bestehende BRIAN-Skript bleibt bytegleich.

Bestandene Prüfungen:

- Vollständiger lokaler FFmpeg-Decode beider Originaldateien: Exitcode 0, keine Fehlermeldungen.
- GitHub-Asset-Größen und SHA-256 entsprechen den lokalen Originalen.
- Neun Rica-und-Rico-Regressionstests, einschließlich echter Wiedergabe beider Originale, pausiertem Sprachwechsel mit Positionsübernahme, unabhängiger BRIAN-Sprachwahl, Tastatur, Fehlerfall, No-JavaScript, mobiler Breite, Lautstärke und Vollbild.
- Zehn bestehende BRIAN-Regressionstests mit tatsächlicher V21.2-Wiedergabe. Ein allgemeiner No-JavaScript-Testselektor wurde auf `#brian-film noscript` begrenzt, weil die Seite nun zwei Player enthält; BRIAN-Verhalten unverändert.
- Öffentliche HTML-, JavaScript-, Manifest- und Posterdateien bytegleich mit dem Repository-Stand geprüft.
- Vollständige anonyme öffentliche Downloads beider MP4s: HTTP 200, Bytegrößen und SHA-256 korrekt. HTTP-206-Range-Anfragen erfolgreich.
- Tatsächliche öffentliche Chromium-Wiedergabe beider Sprachen auf Desktop und Pixel-7-Smartphone-Emulation: Bild und Audio dekodiert, 1920 × 1080, korrekte Dauer, keine Medien- oder JavaScript-Fehler; Sprung auf 30 Sekunden mit anschließendem Weiterlaufen bestanden.
- Öffentliche Screenshots auf Desktop und Smartphone-Emulation visuell geprüft.

Nicht behauptet: physisches Smartphone, Safari/iOS, vollständige menschliche Sichtung oder sprachliche Prüfung des gesamten Inhalts. GitHubs öffentliche Dateiauslieferung verwendet `application/octet-stream`; die getestete Chromium-Wiedergabe und Range-Anfragen funktionieren dennoch. Dies ist kein adaptiver Streamingdienst.

## Grenzen und Sicherung

BRIAN V21.2, die vorhandenen PDF-Links und die Navigation bleiben unverändert. Keine Änderungen an der übrigen Website-Ausrichtung, Vita, Chat-App, Domain, DNS oder Hosting. Veröffentlichung weiterhin über das bestehende GitHub-Pages-Repository, nicht über das separate Manus-Chat-Projekt.

Die vollständigen Filme sind als GitHub-Release-Assets gesichert; Website-Code, Manifest, Poster und Tests im Repository. Die Original-Uploads befinden sich zusätzlich in dieser Manus-Sandbox. Kein automatischer Download auf Franks Windows-Rechner. Für eine lokale Windows-Sicherung muss Frank die beiden MP4s selbst herunterladen.

Maschinenlesbare öffentliche Prüfresultate: `rica-rico-kapitel6-f8-public-verification.json` im selben Dokumentationsordner. Wiederholbare Prüfungen: `tests/test_rica_rico_film.py`, `tests/check_rica_public.py` und die bestehenden BRIAN-Tests.
