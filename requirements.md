# Anforderungen der Martin-Field-Hauptwebsite

## Bestehende Website

Die öffentliche Hauptwebsite `https://martin-field.org` ist eine statische GitHub-Pages-Website aus `fmpueschel-ctrl/martin-field`, Branch `main`. Texte, PDF-Downloads, Navigation und bestehende Gestaltung bleiben erhalten. Die separate Manus-Chat-App `chat.martin-field.org` gehört nicht zu dieser Änderung.

## BRIAN-Filme, Version V21.3

- Die drei vom Eigentümer bereitgestellten finalen Filmdateien werden auf der Philosophie-Seite unmittelbar beim BRIAN-Werk eingebunden: Deutsch, English und Mandarin / 中文.
- Ein nativer, responsiver Videoplayer mit Vorschaubild, Tonsteuerung, Zeitleiste und Vollbild; kein automatischer Wiedergabestart.
- Sprache bewusst auswählbar. Beim Wechsel wird pausiert; die aktuelle Filmposition bleibt, soweit möglich, erhalten. Der neue Film startet nicht automatisch.
- Videodaten werden erst nach bewusster Auswahl / Wiedergabe geladen; kein vollständiger Vorabdownload.
- Die vorhandenen BRIAN-PDFs bleiben unverändert erreichbar.
- Ein direkter Datei-Link dient als Ausweichmöglichkeit, wenn der Browserplayer scheitert. Große Dateigröße wird vorab genannt.
- Filme bleiben unabhängig von dieser Manus-Sitzung abrufbar. Die über 500 MB großen MP4-Dateien werden nicht in die normale Git-Historie oder die Chat-App aufgenommen.
- Die bestehende Einbindung bleibt erhalten. Am 29. Dezember 2026 ist V21.3 mit dem bereitgestellten Paket ausdrücklich zur Veröffentlichung freigegeben. Ausschließlich dessen unverändertes Update-Skript verwenden; V21.2 lokal und im unveränderten Release als Rückfallversion erhalten. Bei Fehlern V21.2 online belassen.
- Beide korrigierten Szenen, 09:16–09:27,52 und 15:24,52–15:34,28, in allen drei Fassungen kontrollieren. Auflösung, Bildrate, Tonspuren, Untertitel, zwölf Kapitel und Playerfunktionen erhalten; keine zusätzliche qualitätsmindernde Komprimierung.
- Versionierte Film-/Asset-URLs und einen neuen JavaScript-Cache-Schlüssel verwenden; tatsächliche öffentliche Wiedergabe auf Desktop und Smartphone-Emulation prüfen. Physische Geräte nicht ohne Prüfung als getestet ausgeben.
- Update-Skript, Patchdaten, Archiv, Paket-Anleitung und private Prüfsummenliste werden nicht veröffentlicht. Ausschließlich BRIAN-Filmsektion, ihre versionierten Assets und die zugehörigen Tests/Dokumentation aktualisieren; alle übrigen Werke, insbesondere Rica und Rico, bleiben unverändert.
- Die neuen Titel wortgetreu übernehmen und bei der Sprachwahl auch auf der Website anzeigen: „Eine größtmögliche Evolution der Menschheit.“, „An Ultimate Evolution of Humanity.“, „人类的一种终极进化“. Titel im Film bei etwa 00:20 und 49:20 sowie Ausblendungen bei etwa 00:25 und 49:30 prüfen.
- Alle zwölf mitgelieferten Prüfsummen müssen bestehen. Sechs VTT-Dateien, Poster und Manifest unverändert nach `assets/brian-v21-3/` übernehmen; vorhandene chinesische Zusatzuntertitel beim deutschen Film erhalten. Keine neue Übersetzung und kein Neurendern. Nach Veröffentlichung drei vollständige anonyme öffentliche Downloads gegen die mitgelieferten SHA-256 prüfen.

## Rica und Rico, Kapitel 6, Fassung 8

- Die am 29. Dezember 2026 hochgeladenen Dateien `Rica_und_Rico_Kapitel6_Fassung_8_Deutsch.mp4` und `Rica_und_Rico_Kapitel6_Fassung_8_Englisch.mp4` werden auf derselben Philosophie-Seite wie die BRIAN-Filme veröffentlicht, als eigener Werkeintrag direkt nach BRIAN.
- Es handelt sich um zwei Sprachfassungen von Kapitel 6, nicht um zwei verschiedene Kapitel. Fassung 8 wird entsprechend den Dateinamen sichtbar bezeichnet; eine inhaltliche Versionsprüfung ohne Vergleichsversion wird nicht behauptet.
- Beide Originaldateien bleiben bytegenau erhalten. Keine Video-Neucodierung oder zusätzliche Komprimierung; Dauer, Auflösung, Bildrate und Audio bleiben erhalten. Große Videos liegen als separate GitHub-Release-Assets außerhalb der normalen Git-Historie.
- Ein unabhängiger nativer Player mit Deutsch-/English-Auswahl, Vorschaubild aus dem gelieferten Film, Tonsteuerung, Zeitleiste, Vollbild, `playsinline` und `preload="none"`; kein Autoplay und kein Video-Download beim initialen Seitenaufruf.
- Sprachwechsel pausiert und übernimmt die Position soweit möglich. Direkte MP4-Links dienen als Ausweich- und Downloadmöglichkeit, einschließlich Angabe der Dateigrößen.
- Es werden keine neuen Untertitel, Kapiteltracks, Übersetzungen oder zusätzlichen Kapitel erzeugt. Vorhandene Tracks in den Originalen bleiben durch die unveränderte Veröffentlichung erhalten.
- Rica-und-Rico-Player, Skript, Fassung-8-Assets und Release bleiben unverändert. BRIAN wird unabhängig auf die freigegebene V21.3 aktualisiert; die ältere V21.2 bleibt erhalten. PDF-Links und Navigation unverändert. Keine Arbeiten an der separaten Chat-App, Vita, Gesamtstruktur, Domain oder Hosting-Konfiguration.
- Lokale Interaktions- und echte Wiedergabetests sowie öffentliche Dateien/Range-Anfragen und Wiedergabe auf Desktop und Smartphone-Emulation prüfen. Sicherung im bestehenden GitHub-Repository; kein automatischer Download auf Franks Windows-Rechner.
