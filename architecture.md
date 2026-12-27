# Architektur: Martin Field

## Bestehender Betrieb

- Statische HTML-Website mit Inline-CSS, ausgeliefert über GitHub Pages aus Repository-Root auf `main`.
- Domain `martin-field.org`; CNAME und DNS unverändert lassen.
- Das Repository enthält auch historische App-Dateien. Für diese Änderung sind ausschließlich die statischen Hauptwebsite-Dateien relevant.
- Keine Migration zu Manus Hosting und keine Änderungen im getrennten Projekt `/home/ubuntu/pueschel-universe`.

## BRIAN V21

Die vorhandene dunkle Gestaltung mit blauen/lila Akzenten, Schrift und Werk-Karten wird wiederverwendet. Die Filmsektion sitzt innerhalb der vorhandenen BRIAN-Karte auf `philosophy.html`, vor den unveränderten PDF-Links. Anker: `#brian-film`.

Browser-native HTML5-Wiedergabe (`video`, H.264/AAC), `controls`, `playsinline`, `preload="none"`; kein Autoplay. Drei klar beschriftete Sprachbuttons. Ein kleines externes Vanilla-JavaScript-Modul verwaltet die Quellen, Statusmeldung und den sicheren Sprachwechsel; bei Fehlern bleiben direkte Links nutzbar. Native Tastatur-/Vollbildfunktionen nicht ersetzen.

Die MP4-Dateien liegen als versionierte Release-Assets `brian-v21` im bestehenden GitHub-Repository, außerhalb der Git-Historie. Dauerhafte `github.com/.../releases/download/brian-v21/...`-Links statt temporärer Sitzungs-URLs verwenden. Originaldateien unverändert bewahren. GitHub Releases ist kein adaptiver Streamingdienst; Browser lädt per HTTP-Range, soweit vom Host unterstützt. Dateigrößen und die mögliche Datenlast auf Mobilgeräten nennen. Öffentliche Datei- und Range-Abrufbarkeit vor endgültiger Freigabe prüfen; nicht ungeprüft behaupten.

Posterframe und aus vorhandenen eingebetteten Untertiteln extrahierte WebVTT-Dateien sind kleine statische Assets im Repository. Keine neuen Texte oder Tonspuren generieren. Metadaten und Pflegeanleitung unter `docs/brian-v21.md`.

## Prüfungen

HTML-Struktur und Links, drei korrekte Quellen, keine Autoplay-/Vorabladeanforderung, Sprachwechsel und Fehlerfall prüfen. Lokale Wiedergabe der Originale und später öffentliche HTTP-Range-Antworten getrennt verifizieren. Veröffentlichte Wiedergabe nicht aus einem erfolgreichen lokalen Test ableiten.
