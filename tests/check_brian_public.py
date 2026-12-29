"""BRIAN V21.3: original-media preview and anonymous public verification.

BRIAN_MEDIA_DIR=/path/to/V21.3 python3 tests/check_brian_public.py --local --titles
python3 tests/check_brian_public.py --downloads --titles --scenes --report /tmp/brian-v21-3.json
No publishing, authentication or database writes. Mobile is Chromium emulation.
"""
import argparse
import functools
import hashlib
import http.server
import json
from pathlib import Path
import threading
import time
import urllib.request

from playwright.sync_api import sync_playwright
from test_brian_film import FILES, RELEASE, ROOT, TITLES, MEDIA, PreviewHandler


def check_range(filename):
    request = urllib.request.Request(RELEASE + filename, headers={'Range': 'bytes=0-1023'})
    with urllib.request.urlopen(request, timeout=60) as response:
        body = response.read(2048)
        result = {'file': filename, 'status': response.status,
                  'content_type': response.headers.get('Content-Type'),
                  'content_range': response.headers.get('Content-Range'),
                  'received_bytes': len(body)}
    assert result['status'] == 206 and len(body) == 1024, result
    assert result['content_range'].startswith('bytes 0-1023/'), result
    return result


def check_downloads():
    manifest = json.loads((ROOT / 'assets/brian-v21-3/brian-v21-3.json').read_text())
    results = []
    for film in manifest['versions']:
        print('Prüfe vollständigen anonymen Download:', film['file'], flush=True)
        digest = hashlib.sha256()
        size = 0
        with urllib.request.urlopen(RELEASE + film['file'], timeout=120) as response:
            status = response.status
            while chunk := response.read(1024 * 1024):
                size += len(chunk)
                digest.update(chunk)
        assert status == 200 and size == film['bytes'], (status, size, film['bytes'])
        assert digest.hexdigest() == film['sha256'], film['file']
        results.append({'file': film['file'], 'bytes': size, 'sha256': digest.hexdigest(), 'pass': True})
    return results


def scene_check(page, player, start, finish, capture, out=None, fade_out=None):
    player.evaluate('(v, time) => { v.pause(); v.currentTime = time; }', start)
    page.wait_for_function('(time) => { const v=document.getElementById("brian-film-player"); return !v.seeking && v.readyState >= 2 && Math.abs(v.currentTime-time)<0.15; }', arg=start, timeout=60000)
    before = player.evaluate('(v) => v.getVideoPlaybackQuality().totalVideoFrames')
    player.evaluate('(v) => v.play()')
    page.wait_for_function('(time) => document.getElementById("brian-film-player").currentTime >= time', arg=capture, timeout=60000)
    if out:
        player.screenshot(path=str(out))
    page.wait_for_function('(time) => document.getElementById("brian-film-player").currentTime >= time', arg=finish, timeout=60000)
    if fade_out:
        player.screenshot(path=str(fade_out))
    result = player.evaluate('(v) => ({time:v.currentTime, frames:v.getVideoPlaybackQuality().totalVideoFrames, dropped:v.getVideoPlaybackQuality().droppedVideoFrames, error:v.error?.code, width:v.videoWidth, height:v.videoHeight, audioDecoded:v.webkitAudioDecodedByteCount > 0})')
    assert result.get('error') is None and result['frames'] > before, result
    assert (result['width'], result['height']) == (1920, 1080), result
    player.evaluate('(v) => v.pause()')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--local', action='store_true')
    parser.add_argument('--scenes', action='store_true')
    parser.add_argument('--titles', action='store_true')
    parser.add_argument('--downloads', action='store_true')
    parser.add_argument('--mobile', action='store_true')
    parser.add_argument('--report')
    parser.add_argument('--screenshots')
    args = parser.parse_args()
    screenshots = Path(args.screenshots) if args.screenshots else None
    if screenshots:
        screenshots.mkdir(parents=True, exist_ok=True)
    report = {'version': 'V21.3', 'pass': False, 'range_checks': [], 'downloads': [], 'playback': []}
    server = None
    url = 'https://martin-field.org/philosophy.html?brian-check=' + str(time.time_ns()) + '#brian-film'
    if args.local:
        assert MEDIA and all((MEDIA / file).is_file() for file in FILES.values()), 'Set BRIAN_MEDIA_DIR to the V21.3 originals.'
        assert not args.downloads, '--downloads is for the public release only.'
        handler = functools.partial(PreviewHandler, directory=str(ROOT))
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
        server.daemon_threads = True
        threading.Thread(target=server.serve_forever, daemon=True).start()
        origin = f'http://127.0.0.1:{server.server_port}'
        url = origin + '/philosophy.html#brian-film'
    else:
        report['range_checks'] = [check_range(file) for file in FILES.values()]
        if args.downloads:
            report['downloads'] = check_downloads()
    report['website'] = 'local-original-media-preview' if args.local else url
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
            modes = ['desktop', 'smartphone-emulated'] if args.scenes or args.mobile else ['desktop']
            for mode in modes:
                options = {'viewport': {'width': 1360, 'height': 1100}} if mode == 'desktop' else dict(p.devices['Pixel 7'])
                context = browser.new_context(**options)
                page = context.new_page()
                if args.local:
                    page.route(RELEASE + '*', lambda route: route.fulfill(status=302, headers={
                        'location': origin + '/__media__/' + route.request.url.rsplit('/', 1)[-1]
                    }))
                errors, requests = [], []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.on('request', lambda request: requests.append(request.url))
                response = page.goto(url, wait_until='networkidle', timeout=60000)
                assert response.status == 200
                player = page.locator('#brian-film-player')
                assert player.count() == 1 and player.get_attribute('preload') == 'none'
                assert player.get_attribute('autoplay') is None
                assert 'V21.3' in page.locator('#brian-film .film-meta').inner_text()
                assert not any('.mp4' in request for request in requests), requests
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                rica_source = page.locator('#rica-rico-player').get_attribute('src')
                if screenshots:
                    page.locator('#brian-film').screenshot(path=str(screenshots / f'{mode}-player.png'))
                for language, filename in FILES.items():
                    print(f'{mode}: prüfe {language}', flush=True)
                    page.locator(f'[data-film-language="{language}"]').click()
                    assert player.get_attribute('src') == RELEASE + filename
                    line = page.locator('#brian-film-subtitle')
                    assert (line.get_attribute('lang'), line.text_content()) == TITLES[language]
                    assert player.evaluate('(v) => v.paused')
                    page.locator('#brian-film-start').click()
                    page.wait_for_function('(() => {const v=document.getElementById("brian-film-player"); return v.currentTime > 0.3 && v.getVideoPlaybackQuality().totalVideoFrames > 0;})()', timeout=60000)
                    info = player.evaluate('(v) => ({width:v.videoWidth, duration:v.duration, frames:v.getVideoPlaybackQuality().totalVideoFrames, error:v.error?.code})')
                    assert info['width'] == 1920 and info['frames'] > 0 and info.get('error') is None, info
                    assert abs(info['duration'] - 2983.4) < 0.01
                    info.update({'language': language, 'mode': mode, 'website_title': line.text_content()})
                    chapters = player.locator('track[kind="chapters"]')
                    chapters.evaluate('(e) => e.track.mode="hidden"')
                    page.wait_for_function('document.querySelector("#brian-film-player track[kind=chapters]").track.cues?.length === 12', timeout=30000)
                    info['chapters'] = 12
                    if args.titles:
                        for name, start, finish, capture in [('opening-title', 19.0, 26.0, 20.0), ('closing-title', 2959.0, 2971.0, 2960.0)]:
                            target = screenshots / f'{mode}-{language}-{name}.png' if screenshots else None
                            fade = screenshots / f'{mode}-{language}-{name}-fade.png' if screenshots else None
                            info[name] = scene_check(page, player, start, finish, capture, target, fade)
                            print(f'{mode} {language}: {name} einschließlich Ausblendung bei normaler Wiedergabe bestanden', flush=True)
                    if args.scenes:
                        for name, start, finish, capture in [('bicycle', 552.0, 568.8, 560.0), ('lennard', 921.0, 935.2, 929.0)]:
                            target = screenshots / f'{mode}-{language}-{name}.png' if screenshots else None
                            info[name] = scene_check(page, player, start, finish, capture, target)
                    if args.scenes or args.titles:
                        tracks = player.locator('track[kind="subtitles"]')
                        tracks.first.evaluate('(e) => e.track.mode="showing"')
                        page.wait_for_function('document.querySelector("#brian-film-player track[kind=subtitles]").readyState === 2', timeout=30000)
                        player.evaluate('(v) => { v.pause(); v.currentTime=2782; }')
                        page.wait_for_function('!document.getElementById("brian-film-player").seeking', timeout=60000)
                        player.evaluate('(v) => v.play()')
                        page.wait_for_function('document.getElementById("brian-film-player").currentTime > 2782.2', timeout=60000)
                        active = tracks.first.evaluate('(e) => Array.from(e.track.activeCues || [], c => c.text)')
                        assert active, f'No subtitle at 46:22: {language}'
                        info['subtitle_46_22'] = active
                        if language == 'de':
                            extra = tracks.nth(1)
                            extra.evaluate('(e) => e.track.mode="hidden"')
                            page.wait_for_function('document.querySelector("#brian-film-player track[srclang=zh]").readyState === 2', timeout=30000)
                            info['extra_chinese_subtitle_cues'] = extra.evaluate('(e) => e.track.cues.length')
                            assert info['extra_chinese_subtitle_cues'] > 0
                    else:
                        info['seek_to_120s'] = scene_check(page, player, 120, 120.3, 120.2)
                    player.evaluate('(v) => {v.pause(); v.currentTime=0;}')
                    page.wait_for_function('!document.getElementById("brian-film-player").seeking', timeout=60000)
                    assert page.locator('#rica-rico-player').get_attribute('src') == rica_source
                    report['playback'].append(info)
                assert not errors, errors
                for filename in ('BRIAN.pdf', 'BRIAN_English.pdf', 'BRIAN_Chinese.pdf'):
                    assert page.locator(f'a[href="{filename}"]').count() == 1
                context.close()
            browser.close()
    finally:
        if server:
            server.shutdown()
            server.server_close()
    report['pass'] = True
    if args.report:
        Path(args.report).write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    print('Alle angeforderten BRIAN-V21.3-Prüfungen bestanden.', flush=True)


if __name__ == '__main__':
    main()
