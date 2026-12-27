# BRIAN V21 – Veröffentlichung und Prüfung

Stand: 27. Dezember 2026, 17:29 Uhr MEZ. Die Filmsektion ist öffentlich unter `https://martin-field.org/philosophy.html#brian-film` erreichbar. Frank hat die konkrete Desktop-/Handy-Einbindung vorher mit „Ja, so veröffentlichen“ freigegeben. Die separate Chat-App wurde nicht inhaltlich verändert.

## Originalfilme

GitHub-Repository: `fmpueschel-ctrl/martin-field`. Release: `https://github.com/fmpueschel-ctrl/martin-field/releases/tag/brian-v21`. Release-ID: `499748221`. Veröffentlicht am 27. Dezember 2026 um 16:27:13 UTC. Es sind ausschließlich die drei freigegebenen Original-MP4-Dateien angehängt; das interne Vorbereitungsarchiv wurde vor der Veröffentlichung entfernt.

| Fassung | Release-Asset-ID | SHA-256 |
|---|---:|---|
| Deutsch | 953185638 | 360dfabbfdc189f572aae67b683f07eefeb778bd5f1785cbdd265efe10015274 |
| English | 953187950 | 32113a5c76a3a03b06661e319469dc27740c426631602f710cdfc54ede66239e |
| Mandarin | 953192842 | 0aebd8ac4c17c94c9fe9e9d421a342be054572ec2f51ef666c01c64a20c69677 |

Die Größen und SHA-256-Prüfsummen aller Release-Assets stimmen mit den vom Eigentümer hochgeladenen Originalen überein. Keine Neucodierung oder Neuverpackung erforderlich. Große MP4-Dateien liegen außerhalb der Git-Historie; Source, Poster und VTT-Dateien liegen im Repository auf `main`.

## Erfolgreiche Prüfungen

Neun lokale Browser-Regressionstests prüfen native Controls, erhaltene PDF-Links und Untertiteldateien, keinen MP4-Abruf beim erstmaligen Seitenaufruf, Sprachwahl ohne Autostart, Tastaturbedienung, echten Netzwerkfehler mit Downloadfallback, mobile Breite, Betrieb ohne JavaScript, tatsächliches Abspielen aller drei Originalfilme sowie Positionsübernahme nach Sprachwechsel.

Zusätzlich wurden nach dem GitHub-Pages-Deployment direkt auf der öffentlichen Hauptwebsite alle drei Sprachfassungen anonym im Headless-Chromium-Browser angespielt. Für jede Fassung wurden echte decodierte Frames mit 1920 × 1080, 2.983,4 Sekunden Laufzeit und kein Playerfehler bestätigt. Vorspulen auf Minute 2 und anschließende Wiedergabe funktionierten bei allen drei Filmen.

Anonyme Requests mit `Range: bytes=0-1023` ergaben bei jedem öffentlichen Film HTTP 206, den passenden Content-Range und genau 1.024 Bytes. Die Release-Metadaten nennen `video/mp4`; der Dateiserver liefert `application/octet-stream`. Die tatsächliche Chromium-Wiedergabe funktioniert trotz dieses CDN-MIME-Typs. Die öffentliche CDN-Wiedergabe wird damit nicht nur aus lokalen Tests abgeleitet. Andere Browser wie Safari wurden nicht gesondert getestet.

Alle kleinen Player-Assets und alle drei BRIAN-PDFs liefern öffentlich HTTP 200 mit passendem MIME-Typ, einschließlich `text/vtt` für alle vier Untertiteldateien. CNAME, DNS, andere Texte und PDF-Dateien sind unverändert. Die Hauptwebsite wird von GitHub Pages ausgeliefert; ein vorhandener historischer FTP-Workflow wurde nicht verändert.

## Wiederholbare Prüfung

`BRIAN_MEDIA_DIR=/home/ubuntu/upload python3 tests/test_brian_film.py` für die lokalen Originale, sofern dort vorhanden.

`python3 tests/check_brian_public.py` für öffentliche HTTP-Range-Anfragen, Website-Player, tatsächliche Wiedergabe und Vorspulen. Keine Authentifizierung und keine Produktionsdatenänderung erforderlich. Details zur Sandbox-Zertifikatseinstellung und Installation der Testwerkzeuge in `docs/brian-v21.md`.
