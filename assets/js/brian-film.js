(() => {
    'use strict';

    const player = document.getElementById('brian-film-player');
    const status = document.getElementById('brian-film-status');
    const titleLine = document.getElementById('brian-film-subtitle');
    const buttons = Array.from(document.querySelectorAll('[data-film-language]'));
    const start = document.getElementById('brian-film-start');
    if (!player || !status || !buttons.length) return;

    const release = 'https://github.com/fmpueschel-ctrl/martin-field/releases/download/brian-v21-3/';
    const films = {
        de: {
            subtitle: 'Eine größtmögliche Evolution der Menschheit.',
            label: 'Deutsch',
            file: 'BRIAN_V21_3_Deutsch_1080p.mp4',
            tracks: [
                { file: 'BRIAN_V21_de.vtt', language: 'de', label: 'Deutsch' },
                { file: 'BRIAN_V21_de_chapters.vtt', language: 'de', label: 'Kapitel', kind: 'chapters' },
                { file: 'de-zh.vtt', language: 'zh', label: '中文' }
            ]
        },
        en: {
            subtitle: 'An Ultimate Evolution of Humanity.',
            label: 'English',
            file: 'BRIAN_V21_3_English_1080p.mp4',
            tracks: [
                { file: 'BRIAN_V21_en.vtt', language: 'en', label: 'English' },
                { file: 'BRIAN_V21_en_chapters.vtt', language: 'en', label: 'Chapters', kind: 'chapters' }
            ]
        },
        zh: {
            subtitle: '人类的一种终极进化',
            label: 'Mandarin / 中文',
            file: 'BRIAN_V21_3_Mandarin_1080p.mp4',
            tracks: [
                { file: 'BRIAN_V21_zh-Hans.vtt', language: 'zh-Hans', label: '简体中文' },
                { file: 'BRIAN_V21_zh-Hans_chapters.vtt', language: 'zh-Hans', label: '章节', kind: 'chapters' }
            ]
        }
    };

    let selected = 'de';
    let pendingTime = null;

    function readyMessage() {
        return `${films[selected].label} ausgewählt. Mit Play starten.`;
    }

    if (start) {
        start.hidden = false;
        start.addEventListener('click', () => {
            start.hidden = true;
            if (player.error) player.load();
            player.play().catch(() => {
                start.hidden = false;
                status.textContent = 'Die Wiedergabe konnte nicht starten. Bitte erneut versuchen oder die direkten MP4-Links nutzen.';
            });
        });
    }

    player.addEventListener('loadedmetadata', () => {
        if (pendingTime !== null && Number.isFinite(player.duration)) {
            const target = Math.min(pendingTime, Math.max(0, player.duration - 0.1));
            pendingTime = null;
            if (target > 0) player.currentTime = target;
        }
        status.textContent = readyMessage();
    });

    player.addEventListener('playing', () => {
        if (start) start.hidden = true;
        status.textContent = `${films[selected].label} wird abgespielt.`;
    });

    player.addEventListener('error', () => {
        if (start) start.hidden = false;
        status.textContent = 'Der Film konnte nicht geladen werden. Bitte versuche es erneut oder nutze die direkten MP4-Links unter dem Player.';
    });

    buttons.forEach(button => {
        button.addEventListener('click', () => {
            const language = button.dataset.filmLanguage;
            if (!Object.hasOwn(films, language) || language === selected) return;

            const position = player.readyState > 0 ? player.currentTime : (pendingTime ?? 0);
            player.pause();
            selected = language;
            pendingTime = Number.isFinite(position) ? position : 0;
            const film = films[language];
            if (titleLine) {
                titleLine.lang = language === 'zh' ? 'zh-Hans' : language;
                titleLine.textContent = film.subtitle;
            }

            if (start) {
                start.hidden = false;
                start.setAttribute('aria-label', `BRIAN auf ${film.label} starten`);
            }
            player.setAttribute('aria-label', `BRIAN – Film auf ${film.label}`);
            player.src = release + film.file;
            player.querySelectorAll('track').forEach(track => track.remove());
            film.tracks.forEach(subtitle => {
                const track = document.createElement('track');
                track.kind = subtitle.kind || 'subtitles';
                track.src = subtitle.file === 'de-zh.vtt'
                    ? 'assets/brian-v21/de-zh.vtt'
                    : `assets/brian-v21-3/${subtitle.file}`;
                track.srclang = subtitle.language;
                track.label = subtitle.label;
                player.appendChild(track);
            });
            buttons.forEach(item => {
                item.setAttribute('aria-pressed', String(item === button));
            });
            status.textContent = readyMessage();
            player.load();
        });
    });
})();
