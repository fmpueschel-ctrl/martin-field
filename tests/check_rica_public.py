"""Anonymous public verification of Rica und Rico, chapter 6, edition 8.

Run after publication:
  python3 tests/check_rica_public.py --output /tmp/rica-public.json
No credentials, mutations, or database access.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import urllib.request

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
RELEASE = 'https://github.com/fmpueschel-ctrl/martin-field/releases/download/rica-rico-kapitel6-fassung8/'
PAGE = 'https://martin-field.org/philosophy.html'


def download_check(film):
    request = urllib.request.Request(RELEASE + film['file'], headers={'User-Agent': 'Rica-Rico-Public-Verification'})
    digest = hashlib.sha256()
    size = 0
    with urllib.request.urlopen(request, timeout=120) as response:
        status = response.status
        content_type = response.headers.get('Content-Type')
        while chunk := response.read(1024 * 1024):
            digest.update(chunk)
            size += len(chunk)
    assert status == 200, status
    assert size == film['bytes'], (size, film['bytes'])
    assert digest.hexdigest() == film['sha256'], digest.hexdigest()
    request = urllib.request.Request(RELEASE + film['file'], headers={'Range': 'bytes=0-1023'})
    with urllib.request.urlopen(request, timeout=60) as response:
        range_status = response.status
        content_range = response.headers.get('Content-Range')
        data = response.read(1025)
    assert range_status == 206, range_status
    assert len(data) == 1024, len(data)
    return {'file': film['file'], 'bytes': size, 'sha256': digest.hexdigest(),
            'content_type': content_type, 'download_status': status,
            'range_status': range_status, 'content_range': content_range, 'pass': True}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path('/tmp/rica-public.json'))
    parser.add_argument('--screenshots', type=Path)
    args = parser.parse_args()
    manifest = json.loads((ROOT / 'assets/rica-rico-kapitel6-f8/manifest.json').read_text())
    report = {'downloads': [], 'playback': [], 'pass': False}
    for language, film in manifest['films'].items():
        print(f'Prüfe vollständigen anonymen Download: {language}', flush=True)
        report['downloads'].append(download_check(film))
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
        configurations = [('desktop', {'viewport': {'width': 1360, 'height': 1100}}),
                          ('smartphone-emulation', p.devices['Pixel 7'])]
        for device, configuration in configurations:
            context = browser.new_context(**configuration)
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            response = page.goto(PAGE + '?rica-check=' + str(time.time_ns()) + '#rica-rico-kapitel6', wait_until='networkidle')
            assert response.status == 200
            page.wait_for_selector('#rica-rico-start:not([hidden])')
            assert page.locator('#rica-rico-kapitel6 .film-meta').inner_text().startswith('Fassung 8')
            player = page.locator('#rica-rico-player')
            brian = page.locator('#brian-film-player')
            brian_source = brian.get_attribute('src')
            assert '/releases/download/brian-v21-' in brian_source
            assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
            for language, film in manifest['films'].items():
                print(f'Prüfe öffentliche Wiedergabe: {device}, {language}', flush=True)
                page.locator(f'[data-rica-language="{language}"]').click()
                assert player.evaluate('(v) => v.paused')
                assert player.get_attribute('src') == RELEASE + film['file']
                page.locator('#rica-rico-start').click()
                page.wait_for_function("document.getElementById('rica-rico-player').currentTime > 0.2 && !document.getElementById('rica-rico-player').paused", timeout=60000)
                page.wait_for_timeout(1200)
                metadata = player.evaluate('(v) => ({width: v.videoWidth, height: v.videoHeight, duration: v.duration, time: v.currentTime, paused: v.paused, error: v.error?.code, frames: v.getVideoPlaybackQuality().totalVideoFrames, hasAudio: v.webkitAudioDecodedByteCount > 0})')
                assert (metadata['width'], metadata['height']) == (1920, 1080), metadata
                assert abs(metadata['duration'] - film['duration_seconds']) < 0.2, metadata
                assert metadata['frames'] > 0 and metadata.get('error') is None, metadata
                player.evaluate('(v) => {v.pause(); v.currentTime = 30;}')
                page.wait_for_function("!document.getElementById('rica-rico-player').seeking && document.getElementById('rica-rico-player').readyState >= 2", timeout=60000)
                if args.screenshots:
                    args.screenshots.mkdir(parents=True, exist_ok=True)
                    page.locator('#rica-rico-kapitel6').screenshot(path=str(args.screenshots / f'{device}-{language}.png'))
                player.evaluate('(v) => v.play()')
                page.wait_for_function("document.getElementById('rica-rico-player').currentTime > 30.2", timeout=60000)
                player.evaluate('(v) => v.pause()')
                assert brian.get_attribute('src') == brian_source
                report['playback'].append({'device': device, 'language': language, 'metadata': metadata, 'seek_seconds': 30, 'pass': True})
            assert errors == [], errors
            context.close()
        browser.close()
    report['pass'] = True
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(f'Alle öffentlichen Prüfungen bestanden: {args.output}', flush=True)


if __name__ == '__main__':
    main()
