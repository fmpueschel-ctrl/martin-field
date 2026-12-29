# Architektur: Martin Field

## Bestehender Betrieb

- Statische HTML-Website mit Inline-CSS, ausgeliefert über GitHub Pages aus Repository-Root auf `main`.
- Domain `martin-field.org`; CNAME und DNS unverändert lassen.
- Das Repository enthält auch historische App-Dateien. Für diese Änderung sind ausschließlich die statischen Hauptwebsite-Dateien relevant.
- Keine Migration zu Manus Hosting und keine Änderungen im getrennten Projekt `/home/ubuntu/pueschel-universe`.

## BRIAN V21.3

Die vorhandene dunkle Gestaltung mit blauen/lila Akzenten, Schrift und Werk-Karten wird wiederverwendet. Die Filmsektion sitzt innerhalb der vorhandenen BRIAN-Karte auf `philosophy.html`, vor den unveränderten PDF-Links. Anker: `#brian-film`.

Browser-native HTML5-Wiedergabe (`video`, H.264/AAC), `controls`, `playsinline`, `preload="none"`; kein Autoplay. Drei klar beschriftete Sprachbuttons. Ein kleines externes Vanilla-JavaScript-Modul verwaltet die Quellen, Statusmeldung und den sicheren Sprachwechsel; bei Fehlern bleiben direkte Links nutzbar. Native Tastatur-/Vollbildfunktionen nicht ersetzen.

Die aktuellen MP4-Dateien liegen als versionierte Release-Assets `brian-v21-3` im bestehenden GitHub-Repository, außerhalb der Git-Historie. Dauerhafte `github.com/.../releases/download/brian-v21-3/...`-Links statt temporärer Sitzungs-URLs verwenden. Der unveränderte Release `brian-v21-2` ist die aktuelle Rückfallversion; `brian-v21` bleibt ebenfalls erhalten. GitHub Releases ist kein adaptiver Streamingdienst; Browser lädt per HTTP-Range. Dateigrößen und die mögliche Datenlast auf Mobilgeräten nennen. Die Originale werden mit dem unveränderten Paket-Skript ohne Neucodierung aus dem geprüften V21.2-Ausgangsstand aktualisiert.

Vorschaubild, Untertitel, Kapitel und Manifest stammen aus dem geprüften V21.3-Paket und liegen unter `assets/brian-v21-3/`; ihre Dateinamen bleiben unverändert. Bereits verfügbare ergänzende chinesische Untertitel für die deutsche Fassung bleiben erhalten. JavaScript bekommt den Cache-Schlüssel `?v=v21.3`. Die mitgelieferte Titelzeile `#brian-film-subtitle` zeigt pro Sprachwahl den jeweiligen neuen Filmuntertitel wortgetreu; die vorhandenen zuschaltbaren VTT-Tracks werden aus dem Paket übernommen. Keine neuen Texte oder Tonspuren generieren. Private Patchdateien und Anleitung bleiben außerhalb des Repositorys.

## Prüfungen

HTML-Struktur und Links, drei korrekte Quellen, keine Autoplay-/Vorabladeanforderung, Sprachwechsel, Fehlerfall, Lautstärke und Vollbild prüfen. Lokale Wiedergabe und öffentliche HTTP-Range-Antworten getrennt verifizieren. V21.3-Prüfung umfasst außerdem vollständige öffentliche Datei-Prüfsummen, bewahrte Filmspuren und Kapitel sowie beide Szenenübergänge und Untertitel bei 46:22 auf Desktop und Smartphone-Emulation. Neue Anfangs- und Endtitel aller drei Sprachen in der Vorschau und in öffentlicher Wiedergabe um 00:20 und 49:20 visuell kontrollieren; die Ausblendungen um 00:25 und 49:30 bei normaler Wiedergabe prüfen. Zusätzliche chinesische Untertitel beim deutschen Film testen. Veröffentlichte Wiedergabe nicht aus einem erfolgreichen lokalen Test ableiten.

## Rica und Rico – Kapitel 6, Fassung 8

Zusätzliche Werk-Karte unmittelbar nach BRIAN auf `philosophy.html`, stabiler Anker `#rica-rico-kapitel6`. Bestehende Karten- und Playergestaltung wiederverwenden, keine neue Website-Struktur. Eigener nativer HTML5-Player mit Deutsch und Englisch. Das separate Modul `assets/js/rica-rico-film.js` arbeitet ausschließlich innerhalb der neuen Sektion und verwendet `data-rica-language`, damit das unveränderte BRIAN-Modul mit `data-film-language` nicht beeinflusst wird.

Die zwei unveränderten MP4-Originale werden im separaten Release `rica-rico-kapitel6-fassung8` unter ihren gelieferten Dateinamen gespeichert. Release zuerst als Entwurf anlegen und Dateien hochladen; erst nach erfolgreicher Medienprüfung veröffentlichen. Ein aus dem Originalfilm entnommenes JPEG-Vorschaubild und ein kleines Metadatenmanifest liegen unter `assets/rica-rico-kapitel6-f8/`. Keine Zusatzuntertitel oder Kapitelmarken erfinden, keine MP4s in die Git-Historie aufnehmen. GitHub Pages und Domain bleiben unverändert; die verfügbare Webdev-Bindung betrifft ausschließlich die getrennte Chat-App und wird nicht für diese Hauptwebsite umkonfiguriert.

Rica-und-Rico-Tests prüfen reale Wiedergabe, pausierten Sprachwechsel mit Positionsübernahme, unabhängige BRIAN-Bedienung, Tastatur, Fehlerfall/Downloadlinks und mobile Breite. Die bestehende BRIAN-Regression erneut laufen lassen. Öffentliche Release-Dateien anonym vollständig herunterladen und gegen die Upload-SHA-256 vergleichen; echte öffentliche Chromium-Wiedergabe von Deutsch und Englisch auf Desktop und Smartphone-Emulation prüfen. Keine Safari- oder physische Smartphone-Prüfung behaupten.
