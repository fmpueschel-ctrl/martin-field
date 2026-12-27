# BRIAN – Filmversion 21

## Ort auf der Website

Die Filme stehen unmittelbar beim BRIAN-Werk auf `https://martin-field.org/philosophy.html#brian-film`. Bestehende Texte und die drei PDF-Downloads bleiben erhalten. Die separate Chat-App wird nicht verändert.

Ein nativer HTML5-Videoplayer startet nur nach bewusstem Play. Die Sprachbuttons wählen Deutsch, English oder Mandarin / 中文. Beim Wechsel pausiert der Film; die bisherige Position wird nach dem Laden der neuen Fassung übernommen. Untertitel sind im nativen Player auswählbar. Ohne JavaScript bleibt der deutsche Player nutzbar; alle Fassungen sind zusätzlich direkt verlinkt.

## Originaldateien

| Datei | Bytes | Laufzeit | Bild und Ton |
|---|---:|---|---|
| BRIAN_V21_Deutsch_1080p.mp4 | 535969633 | 49:43,4 | 1920 × 1080, 25 fps, H.264 / AAC |
| BRIAN_V21_English_1080p.mp4 | 533490566 | 49:43,4 | 1920 × 1080, 25 fps, H.264 / AAC |
| BRIAN_V21_Mandarin_1080p.mp4 | 534535829 | 49:43,4 | 1920 × 1080, 25 fps, H.264 / AAC |

Die MP4-Dateien sind bereits Faststart-fähig (moov vor mdat). Keine Neucodierung nötig. Die Originale sind unverändert als Assets des Releases `brian-v21` im bestehenden Repository `fmpueschel-ctrl/martin-field` gespeichert, nicht als Git-Blobs. Frank hat die konkrete Einbindung am 27. Dezember 2026 freigegeben; der Film-Release ist seit diesem Tag öffentlich.

Basis der dauerhaften Downloadlinks:

`https://github.com/fmpueschel-ctrl/martin-field/releases/download/brian-v21/`

GitHub Releases ist kein adaptiver Videostreamingdienst. Der native Browserplayer verwendet MP4 und HTTP-Range; Qualität passt sich nicht automatisch an das Netz an. Der Nutzer erhält einen Hinweis auf die Dateigröße. Anonyme HTTP-206-Teilabrufe, echte Browser-Wiedergabe und Vorspulen zu Minute 2 wurden nach Veröffentlichung für alle drei Originalfilme erfolgreich geprüft.

## Kleine Website-Assets

`assets/brian-v21/poster.webp` ist ein aus dem Originalfilm bei ca. 00:02 extrahiertes Vorschaubild. Die vier WebVTT-Dateien stammen unverändert inhaltlich aus den eingebetteten Untertitelspuren: `de-de.vtt`, `de-zh.vtt`, `en-en.vtt` und `zh-zh.vtt`. Diese Dateien liegen mit der Website in Git; die großen MP4s nicht.

Player-Markup und Stil: `philosophy.html`. Sprachwechsel: `assets/js/brian-film.js`.

## Aktualisierung

Neue Filmversionen unter neuem Release-Tag speichern und alle Quellen im HTML, JavaScript und in den Tests gemeinsam ändern. Bereits veröffentlichte V21-Originale nicht ohne ausdrücklichen Auftrag ersetzen. GitHub-Pages-Änderungen auf `main` werden automatisch veröffentlicht; erst nach Freigabe dorthin pushen. Domain, CNAME und Chat-App unberührt lassen.

## Prüfung

`python3 tests/test_brian_film.py` prüft die statische Einbindung und Browserinteraktionen mit Playwright. Für einen echten lokalen Wiedergabetest kann `BRIAN_MEDIA_DIR=/home/ubuntu/upload` gesetzt werden; damit werden die lokalen MP4-Originale statt externer Downloads verwendet. Die Tests veröffentlichen nichts und benötigen keine GitHub-Zugangsdaten. Playwright und ein Chromium-Browser müssen installiert sein.

`python3 tests/check_brian_public.py` prüft die anonyme öffentliche Website, die MP4-Teilabrufe und echte Wiedergabe samt Vorspulen. Mit `--local` wird nur die Website lokal geladen; die Filmdateien kommen trotzdem aus dem öffentlichen Release. Es werden keine Filme veröffentlicht oder geändert. Die Browserprüfung verwendet wegen der Sandbox-Netzwerk-CA `ignore_https_errors=True`; Python prüft die Video-HTTPS-Abrufe mit seiner Zertifikatsprüfung.
