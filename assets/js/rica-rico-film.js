(() => {
    'use strict';

    const section = document.getElementById('rica-rico-kapitel6');
    if (!section) return;

    const player = section.querySelector('#rica-rico-player');
    const status = section.querySelector('#rica-rico-status');
    const start = section.querySelector('#rica-rico-start');
    const buttons = Array.from(section.querySelectorAll('[data-rica-language]'));
    if (!player || !status || !buttons.length) return;

    const release = 'https://github.com/fmpueschel-ctrl/martin-field/releases/download/rica-rico-kapitel6-fassung8/';
    const films = {
        de: { label: 'Deutsch', file: 'Rica_und_Rico_Kapitel6_Fassung_8_Deutsch.mp4' },
        en: { label: 'English', file: 'Rica_und_Rico_Kapitel6_Fassung_8_Englisch.mp4' }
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
        status.textContent = 'Das Kapitel konnte nicht geladen werden. Bitte erneut versuchen oder die direkten MP4-Links unter dem Player nutzen.';
    });

    buttons.forEach(button => {
        button.addEventListener('click', () => {
            const language = button.dataset.ricaLanguage;
            if (!Object.hasOwn(films, language) || language === selected) return;

            const position = player.readyState > 0 ? player.currentTime : (pendingTime ?? 0);
            player.pause();
            selected = language;
            pendingTime = Number.isFinite(position) ? position : 0;
            const film = films[language];

            if (start) {
                start.hidden = false;
                start.setAttribute('aria-label', `Rica und Rico, Kapitel 6 auf ${film.label} starten`);
            }
            player.setAttribute('aria-label', `Rica und Rico – Kapitel 6 auf ${film.label}`);
            player.src = release + film.file;
            buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
            status.textContent = readyMessage();
            player.load();
        });
    });
})();
