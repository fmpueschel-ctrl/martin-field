"""BRIAN V21.3 regression tests. Run: python3 tests/test_brian_film.py

Install test tools once: pip install playwright && python3 -m playwright install chromium
Optional actual-media tests: BRIAN_MEDIA_DIR=/path/to/original/videos python3 tests/test_brian_film.py
Optional screenshots: BRIAN_SCREENSHOT_DIR=/tmp/brian-preview ...
No network publishing, GitHub login, or live database access.
"""
import functools
import http.server
import os
from pathlib import Path
import re
import shutil
import threading
import unittest
from urllib.parse import unquote, urlparse

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
MEDIA = Path(os.environ['BRIAN_MEDIA_DIR']).resolve() if os.environ.get('BRIAN_MEDIA_DIR') else None
RELEASE = 'https://github.com/fmpueschel-ctrl/martin-field/releases/download/brian-v21-3/'
TITLES = {
    'de': ('de', 'Eine größtmögliche Evolution der Menschheit.'),
    'en': ('en', 'An Ultimate Evolution of Humanity.'),
    'zh': ('zh-Hans', '人类的一种终极进化'),
}
FILES = {
    'de': 'BRIAN_V21_3_Deutsch_1080p.mp4',
    'en': 'BRIAN_V21_3_English_1080p.mp4',
    'zh': 'BRIAN_V21_3_Mandarin_1080p.mp4',
}


class PreviewHandler(http.server.SimpleHTTPRequestHandler):
    """Static website plus range-enabled access to explicitly supplied test media."""
    def log_message(self, *_args):
        pass

    def send_head(self):
        self.remaining = None
        path = unquote(urlparse(self.path).path)
        if not path.startswith('/__media__/'):
            return super().send_head()
        filename = path.removeprefix('/__media__/')
        if not MEDIA or filename not in FILES.values() or not (MEDIA / filename).is_file():
            self.send_error(404)
            return None
        file = (MEDIA / filename).open('rb')
        size = (MEDIA / filename).stat().st_size
        start, end = 0, size - 1
        requested_range = self.headers.get('Range')
        if requested_range:
            match = re.fullmatch(r'bytes=(\d+)-(\d*)', requested_range)
            if not match:
                file.close()
                self.send_error(416)
                return None
            start = int(match[1])
            if match[2]:
                end = min(int(match[2]), end)
            if start > end or start >= size:
                file.close()
                self.send_response(416)
                self.send_header('Content-Range', f'bytes */{size}')
                self.end_headers()
                return None
        self.send_response(206 if requested_range else 200)
        self.send_header('Content-Type', 'video/mp4')
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Content-Length', str(end - start + 1))
        if requested_range:
            self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.end_headers()
        file.seek(start)
        self.remaining = end - start + 1
        return file

    def copyfile(self, source, outputfile):
        try:
            if self.remaining is None:
                shutil.copyfileobj(source, outputfile)
                return
            while self.remaining:
                chunk = source.read(min(self.remaining, 256 * 1024))
                if not chunk:
                    break
                outputfile.write(chunk)
                self.remaining -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass  # Browsers cancel media requests on pause / source changes.


class BrianFilmTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        handler = functools.partial(PreviewHandler, directory=str(ROOT))
        cls.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
        cls.server.daemon_threads = True
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.origin = f'http://127.0.0.1:{cls.server.server_port}'
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch(headless=True, args=['--no-sandbox'])

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        self.context = self.browser.new_context(viewport={'width': 1360, 'height': 1100})
        self.page = self.context.new_page()
        self.errors = []
        self.page.on('pageerror', lambda error: self.errors.append(str(error)))
        self.requests = []
        self.page.on('request', lambda request: self.requests.append(request.url))
        self.page.route(RELEASE + '*', lambda route: route.abort())
        self.page.goto(self.origin + '/philosophy.html#brian-film')
        self.player = self.page.locator('#brian-film-player')

    def tearDown(self):
        self.assertEqual(self.errors, [])
        self.context.close()

    def select(self, language):
        self.page.locator(f'[data-film-language="{language}"]').click()

    def allow_local_media(self):
        self.page.unroute(RELEASE + '*')
        self.page.route(
            RELEASE + '*',
            lambda route: route.fulfill(status=302, headers={
                'location': self.origin + '/__media__/' + route.request.url.rsplit('/', 1)[-1]
            })
        )

    def test_01_native_player_and_original_pdfs(self):
        self.assertIsNotNone(self.player.get_attribute('controls'))
        self.assertIsNotNone(self.player.get_attribute('playsinline'))
        self.assertIsNone(self.player.get_attribute('autoplay'))
        self.assertEqual(self.player.get_attribute('preload'), 'none')
        self.assertEqual(self.player.get_attribute('src'), RELEASE + FILES['de'])
        self.assertEqual(self.player.locator('track').count(), 3)
        for filename in ('BRIAN.pdf', 'BRIAN_English.pdf', 'BRIAN_Chinese.pdf'):
            self.assertEqual(self.page.locator(f'a[href="{filename}"]').count(), 1)
            self.assertTrue((ROOT / filename).is_file())
        self.assertEqual(self.page.locator('#brian-film .film-links a').count(), 3)
        for source in self.player.locator('track').all():
            subtitle = ROOT / source.get_attribute('src')
            self.assertTrue(subtitle.read_text(encoding='utf-8').startswith('WEBVTT'))

    def test_02_no_media_download_before_play(self):
        self.page.wait_for_timeout(400)
        self.assertTrue(self.player.evaluate('(video) => video.paused'))
        self.assertFalse(any('.mp4' in url for url in self.requests))
        self.assertTrue(self.page.locator('#brian-film-start').is_visible())

    def test_03_languages_and_subtitles(self):
        expected_tracks = {'en': ['en', 'en'], 'zh': ['zh-Hans', 'zh-Hans'], 'de': ['de', 'de', 'zh']}
        for language in ('en', 'zh', 'de'):
            self.select(language)
            self.assertEqual(self.player.get_attribute('src'), RELEASE + FILES[language])
            line = self.page.locator('#brian-film-subtitle')
            self.assertEqual((line.get_attribute('lang'), line.text_content()), TITLES[language])
            self.assertEqual(self.page.locator('[aria-pressed="true"][data-film-language]').count(), 1)
            self.assertEqual(self.page.locator(f'[data-film-language="{language}"]').get_attribute('aria-pressed'), 'true')
            self.assertTrue(self.player.evaluate('(video) => video.paused'))
            self.assertEqual(self.player.locator('track').evaluate_all('(tracks) => tracks.map(track => track.srclang)'), expected_tracks[language])
            self.assertEqual(self.player.get_attribute('preload'), 'none')

    def test_04_keyboard_selection(self):
        button = self.page.locator('[data-film-language="en"]')
        button.focus()
        self.page.keyboard.press('Enter')
        self.assertEqual(self.player.get_attribute('src'), RELEASE + FILES['en'])

    def test_05_real_network_failure_keeps_download_fallback(self):
        self.page.locator('#brian-film-start').click()
        self.page.wait_for_function("/nicht geladen|nicht starten/.test(document.getElementById('brian-film-status').textContent)")
        self.assertEqual(self.page.locator('#brian-film .film-links a').count(), 3)

    def test_06_responsive_layout_and_screenshots(self):
        screenshots = os.environ.get('BRIAN_SCREENSHOT_DIR')
        if screenshots:
            Path(screenshots).mkdir(parents=True, exist_ok=True)
            self.page.locator('#brian-film').screenshot(path=str(Path(screenshots) / 'brian-film-desktop.png'))
        self.page.set_viewport_size({'width': 390, 'height': 844})
        self.assertTrue(self.page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'))
        box = self.player.bounding_box()
        self.assertLessEqual(box['width'], 390)
        self.assertGreater(box['width'], 250)
        if screenshots:
            self.page.set_viewport_size({'width': 390, 'height': 1100})
            self.page.locator('#brian-film').evaluate('(section) => section.scrollIntoView({block: "start"})')
            self.page.locator('#brian-film').screenshot(path=str(Path(screenshots) / 'brian-film-mobile.png'))

    def test_07_javascript_disabled_keeps_player_and_links(self):
        context = self.browser.new_context(java_script_enabled=False)
        try:
            page = context.new_page()
            page.goto(self.origin + '/philosophy.html#brian-film')
            self.assertEqual(page.locator('#brian-film-player').get_attribute('src'), RELEASE + FILES['de'])
            self.assertIn('Ohne JavaScript', page.locator('#brian-film noscript').inner_text())
            self.assertEqual(page.locator('#brian-film-subtitle').text_content(), TITLES['de'][1])
            self.assertEqual(page.locator('#brian-film .film-links a').count(), 3)
        finally:
            context.close()

    @unittest.skipUnless(MEDIA, 'Set BRIAN_MEDIA_DIR for actual original-film playback')
    def test_08_actual_playback_all_three_originals(self):
        self.allow_local_media()
        for language in ('de', 'en', 'zh'):
            self.select(language)
            self.page.locator('#brian-film-start').click()
            self.page.wait_for_function("(() => { const v = document.getElementById('brian-film-player'); return v.currentTime > 0.1 && v.getVideoPlaybackQuality().totalVideoFrames > 0; })()", timeout=25000)
            metadata = self.player.evaluate('(video) => ({width: video.videoWidth, duration: video.duration, error: video.error?.code, frames: video.getVideoPlaybackQuality().totalVideoFrames})')
            self.assertEqual(metadata['width'], 1920)
            self.assertAlmostEqual(metadata['duration'], 2983.4, places=1)
            self.assertIsNone(metadata.get('error'))
            self.assertGreater(metadata['frames'], 0)
            self.player.evaluate('(video) => video.pause()')

    @unittest.skipUnless(MEDIA, 'Set BRIAN_MEDIA_DIR for actual seeking / switching')
    def test_09_resume_position_without_automatic_start(self):
        self.allow_local_media()
        self.page.locator('#brian-film-start').click()
        self.page.wait_for_function("document.getElementById('brian-film-player').currentTime > 0.1")
        self.player.evaluate('(video) => { video.pause(); video.currentTime = 120; }')
        self.page.wait_for_function("!document.getElementById('brian-film-player').seeking")
        self.select('en')
        self.assertTrue(self.player.evaluate('(video) => video.paused'))
        self.page.locator('#brian-film-start').click()
        self.page.wait_for_function("document.getElementById('brian-film-player').currentTime >= 120", timeout=25000)
        self.assertLess(self.player.evaluate('(video) => video.currentTime'), 125)
        self.player.evaluate('(video) => video.pause()')

    def test_10_native_volume_mute_and_fullscreen(self):
        self.player.evaluate('(v) => { v.volume=0.4; v.muted=true; }')
        self.assertAlmostEqual(self.player.evaluate('(v) => v.volume'), 0.4)
        self.assertTrue(self.player.evaluate('(v) => v.muted'))
        self.player.evaluate('(v) => v.requestFullscreen()')
        self.assertTrue(self.page.evaluate('document.fullscreenElement === document.getElementById("brian-film-player")'))
        self.page.evaluate('document.exitFullscreen()')


if __name__ == '__main__':
    unittest.main(verbosity=2)
