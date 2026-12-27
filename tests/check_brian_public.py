"""Verify anonymous release downloads and actual public MP4 playback.

python3 tests/check_brian_public.py --local  # public MP4s, locally prepared website
python3 tests/check_brian_public.py          # public MP4s and deployed website
No authentication, publishing, or live data writes.
"""
import argparse
import functools
import http.server
import json
import threading
import time
import urllib.request

from playwright.sync_api import sync_playwright
from test_brian_film import FILES, RELEASE, ROOT, PreviewHandler


def check_range(filename):
    request = urllib.request.Request(RELEASE + filename, headers={
        'Range': 'bytes=0-1023',
        'User-Agent': 'Martin-Field-BRIAN-Playback-Check/1.0'
    })
    last_error = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                body = response.read(2048)
                result = {
                    'file': filename,
                    'status': response.status,
                    'content_type': response.headers.get('Content-Type'),
                    'content_range': response.headers.get('Content-Range'),
                    'received_bytes': len(body)
                }
                assert response.status == 206, result
                assert len(body) == 1024, result
                assert result['content_range'].startswith('bytes 0-1023/'), result
                print(json.dumps(result), flush=True)
                return result
        except Exception as error:
            last_error = error
            if attempt < 3:
                print(f'Public file not ready yet, retry {attempt + 1}: {filename}', flush=True)
                time.sleep(5)
    raise last_error


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--local', action='store_true')
    parser.add_argument('--report')
    args = parser.parse_args()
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
            # The sandbox uses a network inspection CA not included in Chromium's store.
            context = browser.new_context(ignore_https_errors=True, viewport={'width': 1360, 'height': 1100})
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            response = page.goto(url, wait_until='networkidle', timeout=60000)
            assert response.status == 200
            player = page.locator('#brian-film-player')
            assert player.count() == 1
            assert player.get_attribute('preload') == 'none'
            assert player.get_attribute('autoplay') is None
            for language, filename in FILES.items():
                page.locator(f'[data-film-language="{language}"]').click()
                assert player.get_attribute('src') == RELEASE + filename
                assert player.evaluate('(video) => video.paused')
                page.locator('#brian-film-start').click()
                page.wait_for_function("document.getElementById('brian-film-player').currentTime > 0.3", timeout=60000)
                info = player.evaluate('(video) => ({width: video.videoWidth, duration: video.duration, frames: video.getVideoPlaybackQuality().totalVideoFrames, error: video.error?.code})')
                assert info['width'] == 1920, info
                assert info['frames'] > 0, info
                assert info.get('error') is None, info
                player.evaluate('(video) => { video.pause(); video.currentTime = 120; }')
                page.wait_for_function("!document.getElementById('brian-film-player').seeking && document.getElementById('brian-film-player').currentTime >= 120", timeout=60000)
                page.locator('#brian-film-start').evaluate('(button) => button.hidden = true')
                player.evaluate('(video) => video.play()')
                page.wait_for_function("document.getElementById('brian-film-player').currentTime > 120.2", timeout=60000)
                player.evaluate('(video) => { video.pause(); video.currentTime = 0; }')
                page.wait_for_function("!document.getElementById('brian-film-player').seeking", timeout=60000)
                info['language'] = language
                info['public_seek_to_120s'] = True
                report['playback'].append(info)
                print(json.dumps(info), flush=True)
            assert not errors, errors
            for filename in ('BRIAN.pdf', 'BRIAN_English.pdf', 'BRIAN_Chinese.pdf'):
                assert page.locator(f'a[href="{filename}"]').count() == 1
            context.close()
            browser.close()
    finally:
        if server:
            server.shutdown()
            server.server_close()
    if args.report:
        with open(args.report, 'w', encoding='utf-8') as output:
            json.dump(report, output, indent=2, ensure_ascii=False)
            output.write('\n')
    print('All public range, playback, and seeking checks passed.', flush=True)


if __name__ == '__main__':
    main()
