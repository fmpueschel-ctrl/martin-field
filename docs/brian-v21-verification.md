# BRIAN V21 – Prüfstand vor Veröffentlichung

Stand: 27. Dezember 2026. Die öffentliche Hauptwebsite ist noch unverändert. Die separate Chat-App wurde nicht inhaltlich bearbeitet.

## Sicherung der Originalfilme

GitHub-Repository: `fmpueschel-ctrl/martin-field`. Release-Tag: `brian-v21`. Release-ID: `499748221`. Zustand bei der Prüfung: Entwurf (`draft: true`, `published_at: null`). Alle drei Uploads sind vollständig; Dateigröße und SHA-256 stimmen mit den Original-Uploads überein.

| Fassung | Release-Asset-ID | SHA-256 |
|---|---:|---|
| Deutsch | 953185638 | 360dfabbfdc189f572aae67b683f07eefeb778bd5f1785cbdd265efe10015274 |
| English | 953187950 | 32113a5c76a3a03b06661e319469dc27740c426631602f710cdfc54ede66239e |
| Mandarin | 953192842 | 0aebd8ac4c17c94c9fe9e9d421a342be054572ec2f51ef666c01c64a20c69677 |

GitHub meldet `video/mp4` für alle drei Asset-Metadaten. Ein authentifizierter HEAD-Abruf des deutschen Assets erreicht den Dateiserver mit HTTP 200, korrekter Content-Length und `Accept-Ranges: bytes`; der Dateiserver liefert dabei `application/octet-stream`. Die spätere anonyme Wiedergabe über die öffentlichen Release-Links muss deshalb nach Freigabe gesondert im Browser geprüft werden. Der lokale Test allein belegt nicht die öffentliche CDN-Wiedergabe.

## Lokale Browserprüfung

Die automatisierten Tests prüfen native Controls, erhaltene PDF-Links und Untertiteldateien, keinen MP4-Abruf beim erstmaligen Seitenaufruf, Sprachwahl ohne Autostart, Tastaturbedienung, echten Netzwerkfehler mit erreichbaren Downloadlinks, mobile Breite, Betrieb ohne JavaScript, tatsächliches Abspielen aller drei Originalfilme und Positionsübernahme nach Sprachwechsel. Der Browser decodiert dabei echte Frames in 1920 × 1080; es werden keine Player-Methoden simuliert.

## Noch ausstehend

Freigabe der konkreten Einbindung durch Frank. Danach Release veröffentlichen, Website-Dateien auf `main` pushen und anonyme öffentliche Wiedergabe sowie tatsächliche Range-Anfragen aller drei Filmdateien prüfen. Keine DNS-Änderung erforderlich. Nicht über die Chat-App veröffentlichen.
