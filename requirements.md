# Anforderungen der Martin-Field-Hauptwebsite

## Bestehende Website

Die öffentliche Hauptwebsite `https://martin-field.org` ist eine statische GitHub-Pages-Website aus `fmpueschel-ctrl/martin-field`, Branch `main`. Texte, PDF-Downloads, Navigation und bestehende Gestaltung bleiben erhalten. Die separate Manus-Chat-App `chat.martin-field.org` gehört nicht zu dieser Änderung.

## BRIAN-Filme, Version V21.2

- Die drei vom Eigentümer bereitgestellten finalen Filmdateien werden auf der Philosophie-Seite unmittelbar beim BRIAN-Werk eingebunden: Deutsch, English und Mandarin / 中文.
- Ein nativer, responsiver Videoplayer mit Vorschaubild, Tonsteuerung, Zeitleiste und Vollbild; kein automatischer Wiedergabestart.
- Sprache bewusst auswählbar. Beim Wechsel wird pausiert; die aktuelle Filmposition bleibt, soweit möglich, erhalten. Der neue Film startet nicht automatisch.
- Videodaten werden erst nach bewusster Auswahl / Wiedergabe geladen; kein vollständiger Vorabdownload.
- Die vorhandenen BRIAN-PDFs bleiben unverändert erreichbar.
- Ein direkter Datei-Link dient als Ausweichmöglichkeit, wenn der Browserplayer scheitert. Große Dateigröße wird vorab genannt.
- Filme bleiben unabhängig von dieser Manus-Sitzung abrufbar. Die über 500 MB großen MP4-Dateien werden nicht in die normale Git-Historie oder die Chat-App aufgenommen.
- Die bestehende Einbindung bleibt erhalten; V21.2 ist am 27. Dezember 2026 ausdrücklich zur Veröffentlichung freigegeben. Nur das neue Update wird verwendet; ältere Filmdateien bleiben als Rückfallversion erhalten.
- Beide korrigierten Szenen, 09:16–09:27,52 und 15:24,52–15:34,28, in allen drei Fassungen kontrollieren. Auflösung, Bildrate, Tonspuren, Untertitel, zwölf Kapitel und Playerfunktionen erhalten; keine zusätzliche qualitätsmindernde Komprimierung.
- Versionierte Film-/Asset-URLs und einen neuen JavaScript-Cache-Schlüssel verwenden; tatsächliche öffentliche Wiedergabe auf Desktop und Smartphone-Emulation prüfen. Physische Geräte nicht ohne Prüfung als getestet ausgeben.
- Update-Skript, Patchdaten, Archiv, Paket-Anleitung und private Prüfsummenliste werden nicht veröffentlicht. Keine sonstigen Änderungen an der Website.
