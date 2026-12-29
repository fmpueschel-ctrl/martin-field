# BRIAN V21.3 – Aktualisierung vom 29. Dezember 2026

Vom Eigentümer ausdrücklich beauftragte Aktualisierung ausschließlich der BRIAN-Filmsektion auf der bestehenden Hauptwebsite. Neue Titel im Vorspann und Schlussbild sowie eine entsprechende sprachabhängige Titelzeile auf der Website. Kein Website-Umbau und keine neue Filmproduktion.

## Ort und Versionen

- Filmsektion: https://martin-field.org/philosophy.html#brian-film
- Neue Filmdateien: Release `brian-v21-3` im Repository `fmpueschel-ctrl/martin-field`.
- Rückfallversion: Release `brian-v21-2`, vollständig und unverändert erhalten; zusätzlich private lokale Hardlink-Sicherung in der Manus-Sandbox.
- Kleine Web-Assets: `assets/brian-v21-3/`, acht unverändert aus dem Paket übernommene Dateien. `assets/brian-v21/de-zh.vtt` bleibt für die chinesischen Zusatzuntertitel der deutschen Fassung erhalten.
- JavaScript-Cache-Schlüssel: `assets/js/brian-film.js?v=v21.3`.

## Neue Titel

| Sprachwahl | Wortlaut auf Website und in den Titelbildern |
|---|---|
| Deutsch | Eine größtmögliche Evolution der Menschheit. |
| English | An Ultimate Evolution of Humanity. |
| Mandarin / 简体中文 | 人类的一种终极进化 |

Die Wortwahl, Großschreibung und Satzzeichen stammen aus dem Paket und wurden nicht verändert. Die Titel stehen im Film bei etwa 00:20 und 49:20; die entsprechenden Ausblendungen werden bei normaler Wiedergabe um 00:25 und 49:30 kontrolliert.

## Dateien und technische Eigenschaften

Alle drei Filme: 2983,4 Sekunden, 1920 × 1080, 25 fps, 74.585 Videobilder, H.264/AAC und Faststart. Die Ausgabe entstand ausschließlich mit dem unveränderten `update.py` aus dem bereitgestellten Paket auf Grundlage der passenden V21.2-Dateien. Keine zusätzliche Neucodierung oder Komprimierung.

| Datei | Bytes | SHA-256 |
|---|---:|---|
| BRIAN_V21_3_Deutsch_1080p.mp4 | 547795786 | c603aef891a0cf52c04f84b39f91f8c1a5c956fc0277980ea9ce738d896c0876 |
| BRIAN_V21_3_English_1080p.mp4 | 542259550 | b0a4cb4f7597a952362259352eaa5ba056be99d71c0bb2636ba8fae9f89f9a10 |
| BRIAN_V21_3_Mandarin_1080p.mp4 | 542401450 | be846ca059951252aa95f69c054dd5540f79143f1cf4544552a5fb8c7585a976 |

## Prüfstand vor Veröffentlichung

Alle zwölf Einträge der mitgelieferten `SHA256SUMS.txt` bestanden. Die GitHub-Upload-Größen und Asset-Digests entsprechen dem Manifest.

Unabhängiger alter/neuer Paketvergleich: Audio-, Untertitel- und Datenpakete einschließlich Zeitstempeln unverändert; Codec-Extradata und Kapitelstruktur unverändert. Videoänderungen ausschließlich in den Titelbereichen:

- Deutsch: 16,00–27,96 s und 2951,40–2971,36 s.
- Englisch: 12,00–27,96 s und 2951,40–2971,32 s.
- Mandarin: 12,00–27,96 s und 2951,40–2971,36 s.

Die korrigierten Fahrrad- und Zaunszenen bleiben gegenüber V21.2 paketweise unverändert.

Zehn BRIAN- und neun Rica-und-Rico-Regressionstests mit echten lokalen Filmdateien bestanden. Dazu native Steuerung, Sprachwahl, pausierte Positionsübernahme, kein Autoplay/initialer MP4-Download, Lautstärke, Vollbild, No-JavaScript und Direktlinks. Ein Wiedergabetest wartet jetzt ausdrücklich auf ein dekodiertes Videobild statt nur auf die bereits laufende Audio-Uhr.

Die lokale Vorschau prüfte alle drei Sprachen: wortgetreue Website-Titelzeile, reale Wiedergabe beider Titelbilder mit Ausblendungen, zwölf Kapitel, Untertitel bei 46:22 sowie chinesische Zusatzuntertitel beim deutschen Film. Die Titelbilder wurden außerdem gezielt aus allen drei Dateien geprüft.

## Öffentliche Abnahme

Die Aktualisierung ist veröffentlicht und öffentlich geprüft. Alle drei vollständigen anonymen MP4-Downloads entsprechen den mitgelieferten Bytegrößen und SHA-256-Prüfsummen; HTTP-206-Bereichsanfragen funktionieren. Die öffentliche HTML-Seite, das JavaScript, alle acht neuen Web-Assets und die erhaltenen chinesischen Zusatzuntertitel wurden bytegleich geprüft. Alle drei BRIAN-PDFs bleiben erreichbar.

Alle sechs Sprach-/Gerätekombinationen (Deutsch, Englisch, Mandarin auf Desktop und Pixel-7-Smartphone-Emulation) bestanden die tatsächliche öffentliche Chromium-Wiedergabe: neue Website-Titelzeile, Anfangs- und Endtitel einschließlich Ausblendungen bei normaler Geschwindigkeit, beide früher korrigierten Szenen, zwölf Kapitel und aktive Untertitel bei 46:22. Die chinesische Zusatzoption beim deutschen Film lädt weiterhin. Keine JavaScript- oder Medienfehler festgestellt; Rica-und-Rico-Quelle bleibt beim BRIAN-Sprachwechsel unverändert.

Die sechs öffentlich aufgenommenen Anfangs-/Endtitelbilder und die mobile Darstellung wurden visuell kontrolliert. Keine physische Smartphone- oder Safari-Prüfung und keine vollständige subjektive Sichtung aller 50 Filmminuten behaupten.

Maschinenlesbare Resultate: `brian-v21-3-public-verification.json` und `brian-v21-3-assets-verification.json` in diesem Dokumentationsordner. Die unabhängigen privaten Medienvergleichs- und Update-Arbeitsdateien bleiben außerhalb des Repositorys.

## Unveränderte Inhalte und Sicherung

Rica und Rico (Kapitel 6, Fassung 8), seine Dateien und sein Player-Skript, Navigation, Buchtexte, PDFs, übrige Werke und die separate Chat-App bleiben unverändert. Domain, CNAME und GitHub-Pages-Hosting ebenfalls unverändert.

Private Update-Dateien, Patchdaten, Archive, Programme und Sicherungsordner werden nicht veröffentlicht. Große Filme liegen ausschließlich als Release-Assets, nicht als Git-Blobs. Kein automatischer Download auf Franks Windows-Rechner; für eine dortige Sicherung muss er die vollständigen MP4s selbst herunterladen.
