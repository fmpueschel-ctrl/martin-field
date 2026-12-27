"""Anonymous BRIAN V21.2 checks: public files, desktop and smartphone-emulated playback.

python3 tests/check_brian_public.py --local --scenes
python3 tests/check_brian_public.py --scenes --report /tmp/brian-v21-2-check.json
No publishing, authentication, or live data writes. Smartphone is Chromium emulation,
not a physical phone. Install Playwright and Chromium as described in test_brian_film.py.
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
from test_brian_film import FILES, RELEASE, ROOT, PreviewHandler


def check_range(filename):
    request = urllib.request.Request(RELEASE + filename, headers={
        'Range': 'bytes=0-1023', 'User-Agent': 'Martin-Field-BRIAN-Playback-Check/1.0'
    })
    last_error = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                body = response.read(2048)
                result = {'file': filename, 'status': response.status,
                          'content_type': response.headers.get('Content-Type'),
                          'content_range': response.headers.get('Content-Range'),
                          'received_bytes': len(body)}
                assert response.status == 206 and len(body) == 1024, result
                assert result['content_range'].startswith('bytes 0-1023/'), result
                print(json.dumps(result), flush=True)
                return result
        except Exception as error:
            last_error = error
            if attempt < 3:
                print(f'Public file not ready, retry {attempt + 1}: {filename}', flush=True)
                time.sleep(5)
    raise last_error


def scene_check(page, player, start, finish, capture, out):
    player.evaluate('(video, time) => { video.pause(); video.currentTime = time; }', start)
    page.wait_for_function('([start]) => { const v=document.getElementById("brian-film-player"); return !v.seeking && Math.abs(v.currentTime-start)<0.15; }', arg=[start], timeout=60000)
    before = player.evaluate('(v) => v.getVideoPlaybackQuality().totalVideoFrames')
    player.evaluate('(video) => video.play()')
    page.wait_for_function('(time) => document.getElementById("brian-film-player").currentTime >= time', arg=capture, timeout=60000)
    if out:
        player.screenshot(path=str(out))
    page.wait_for_function('(time) => document.getElementById("brian-film-player").currentTime >= time', arg=finish, timeout=60000)
    result = player.evaluate('(v) => ({time:v.currentTime, frames:v.getVideoPlaybackQuality().totalVideoFrames, dropped:v.getVideoPlaybackQuality().droppedVideoFrames, error:v.error?.code, width:v.videoWidth, height:v.videoHeight})')
    assert result.get('error') is None and result['frames'] > before, result
    assert result['width'] == 1920 and result['height'] == 1080, result
    player.evaluate('(v) => v.pause()')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--local', action='store_true')
    parser.add_argument('--scenes', action='store_true')
    parser.add_argument('--report')
    parser.add_argument('--screenshots')
    args = parser.parse_args()
    screenshots = Path(args.screenshots) if args.screenshots else None
    if screenshots:
        screenshots.mkdir(parents=True, exist_ok=True)
    report = {'range_checks': [check_range(file) for file in FILES.values()], 'playback': []}
    server = None
    url = 'https://martin-field.org/philosophy.html#brian-film'
    if args.local:
        handler = functools.partial(PreviewHandler, directory=str(ROOT))
        server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
        server.daemon_threads = True
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f'http://127.0.0.1:{server.server_port}/philosophy.html#brian-film'
    report['website'] = 'local-preparation' if args.local else url
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
            modes = ['desktop', 'smartphone-emulated'] if args.scenes else ['desktop']
            for mode in modes:
                options = {'viewport': {'width':1360, 'height':1100}}
                if mode != 'desktop':
                    options = dict(p.devices['Pixel 7'])
                # Sandbox network CA is not included in Chromium's certificate store.
                context = browser.new_context(ignore_https_errors=True, **options)
                page = context.new_page()
                errors = []
                requests = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.on('request', lambda request: requests.append(request.url))
                response = page.goto(url, wait_until='networkidle', timeout=60000)
                assert response.status == 200
                player = page.locator('#brian-film-player')
                assert player.count() == 1 and player.get_attribute('preload') == 'none'
                assert player.get_attribute('autoplay') is None
                assert 'V21.2' in page.locator('#brian-film .film-meta').inner_text()
                assert not any('.mp4' in request for request in requests), requests
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                if screenshots:
                    page.locator('#brian-film').screenshot(path=str(screenshots / f'{mode}-player.png'))
                for language, filename in FILES.items():
                    print(f'{mode}: checking {language}', flush=True)
                    page.locator(f'[data-film-language="{language}"]').click()
                    assert player.get_attribute('src') == RELEASE + filename
                    assert player.evaluate('(video) => video.paused')
                    page.locator('#brian-film-start').click()
                    page.wait_for_function('document.getElementById("brian-film-player").currentTime > 0.3', timeout=60000)
                    info = player.evaluate('(v) => ({width:v.videoWidth, duration:v.duration, frames:v.getVideoPlaybackQuality().totalVideoFrames, error:v.error?.code})')
                    assert info['width'] == 1920 and info['frames'] > 0 and info.get('error') is None, info
                    assert abs(info['duration'] - 2983.4) < 0.01
                    info.update({'language':language, 'mode':mode})
                    chapters = player.locator('track[kind="chapters"]')
                    assert chapters.count() == 1
                    chapters.evaluate('(element) => element.track.mode="hidden"')
                    page.wait_for_function('document.querySelector("#brian-film-player track[kind=chapters]").track.cues?.length === 12', timeout=15000)
                    info['chapters'] = 12
                    if args.scenes:
                        for name,start,finish,capture in [('bicycle',552.0,568.8,560.0),('lennard',921.0,935.2,929.0)]:
                            target = screenshots / f'{mode}-{language}-{name}.png' if screenshots else None
                            info[name] = scene_check(page, player, start, finish, capture, target)
                            print(f'{mode} {language}: {name} transition played at normal speed', flush=True)
                        # Verify the updated primary subtitle track is active at 46:22.
                        tracks = player.locator('track[kind="subtitles"]')
                        tracks.first.evaluate('(element) => element.track.mode="showing"')
                        page.wait_for_function('document.querySelector("#brian-film-player track[kind=subtitles]").readyState === 2', timeout=30000)
                        player.evaluate('(v) => { v.pause(); v.currentTime=2782; }')
                        page.wait_for_function('!document.getElementById("brian-film-player").seeking', timeout=60000)
                        player.evaluate('(v) => v.play()')
                        page.wait_for_function('document.getElementById("brian-film-player").currentTime > 2782.2', timeout=60000)
                        active = tracks.first.evaluate('(element) => Array.from(element.track.activeCues || [], cue => cue.text)')
                        assert active, f'No subtitle active at 46:22: {language}'
                        info['subtitle_46_22'] = active
                    else:
                        info['seek_to_120s'] = scene_check(page,player,120,120.3,120.2,None)
                    player.evaluate('(v) => { v.pause(); v.currentTime=0; }')
                    page.wait_for_function('!document.getElementById("brian-film-player").seeking', timeout=60000)
                    report['playback'].append(info)
                    print(json.dumps(info,ensure_ascii=False),flush=True)
                assert not errors, errors
                for filename in ('BRIAN.pdf','BRIAN_English.pdf','BRIAN_Chinese.pdf'):
                    assert page.locator(f'a[href="{filename}"]').count()==1
                context.close()
            browser.close()
    finally:
        if server:
            server.shutdown(); server.server_close()
    if args.report:
        Path(args.report).write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print('Public range, player, playback, chapter, scene and subtitle checks passed.',flush=True)


if __name__ == '__main__':
    main()
