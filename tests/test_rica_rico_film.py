"""Rica und Rico chapter 6 tests.

Run: RICA_MEDIA_DIR=/path/to/upload python3 tests/test_rica_rico_film.py
Actual media tests use only the supplied originals, not external publishing.
"""
import functools
import http.server
import os
from pathlib import Path
import threading
import unittest

from playwright.sync_api import sync_playwright
import test_brian_film as shared

ROOT = Path(__file__).resolve().parents[1]
MEDIA = Path(os.environ['RICA_MEDIA_DIR']).resolve() if os.environ.get('RICA_MEDIA_DIR') else None
RELEASE = 'https://github.com/fmpueschel-ctrl/martin-field/releases/download/rica-rico-kapitel6-fassung8/'
FILES = {
    'de': 'Rica_und_Rico_Kapitel6_Fassung_8_Deutsch.mp4',
    'en': 'Rica_und_Rico_Kapitel6_Fassung_8_Englisch.mp4',
}


class RicaRicoFilmTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        shared.MEDIA = MEDIA
        shared.FILES = FILES
        handler = functools.partial(shared.PreviewHandler, directory=str(ROOT))
        cls.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
        cls.server.daemon_threads = True
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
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
        self.requests = []
        self.page.on('pageerror', lambda error: self.errors.append(str(error)))
        self.page.on('request', lambda request: self.requests.append(request.url))
        self.page.route(RELEASE + '*', lambda route: route.abort())
        self.page.route(shared.RELEASE + '*', lambda route: route.abort())
        self.page.goto(self.origin + '/philosophy.html#rica-rico-kapitel6')
        self.player = self.page.locator('#rica-rico-player')

    def tearDown(self):
        self.context.close()
        self.assertEqual(self.errors, [])

    def select(self, language):
        self.page.locator(f'[data-rica-language="{language}"]').click()

    def allow_original_media(self):
        self.page.unroute(RELEASE + '*')
        self.page.route(RELEASE + '*', lambda route: route.fulfill(status=302, headers={
            'location': self.origin + '/__media__/' + route.request.url.rsplit('/', 1)[-1]
        }))

    def test_01_native_controls_version_and_downloads(self):
        for attribute in ('controls', 'playsinline'):
            self.assertIsNotNone(self.player.get_attribute(attribute))
        self.assertIsNone(self.player.get_attribute('autoplay'))
        self.assertEqual(self.player.get_attribute('preload'), 'none')
        self.assertEqual(self.player.get_attribute('src'), RELEASE + FILES['de'])
        self.assertIn('Fassung 8', self.page.locator('#rica-rico-kapitel6 .film-meta').inner_text())
        self.assertEqual(self.player.locator('track').count(), 0)
        self.assertEqual(self.page.locator('#rica-rico-kapitel6 .film-links a').count(), 2)
        self.assertTrue((ROOT / self.player.get_attribute('poster')).is_file())

    def test_02_no_initial_media_download(self):
        self.page.wait_for_timeout(400)
        self.assertTrue(self.player.evaluate('(v) => v.paused'))
        self.assertFalse(any('.mp4' in url for url in self.requests))
        self.assertTrue(self.page.locator('#rica-rico-start').is_visible())

    def test_03_independent_languages_and_keyboard(self):
        brian = self.page.locator('#brian-film-player')
        initial_brian = brian.get_attribute('src')
        self.page.locator('[data-rica-language="en"]').focus()
        self.page.keyboard.press('Enter')
        self.assertEqual(self.player.get_attribute('src'), RELEASE + FILES['en'])
        self.assertEqual(brian.get_attribute('src'), initial_brian)
        self.assertTrue(self.player.evaluate('(v) => v.paused'))
        self.page.locator('[data-film-language="zh"]').click()
        self.assertIn('Mandarin', brian.get_attribute('src'))
        self.assertEqual(self.player.get_attribute('src'), RELEASE + FILES['en'])
        self.assertEqual(self.page.locator('[data-rica-language][aria-pressed="true"]').count(), 1)
        self.select('de')
        self.assertEqual(self.player.get_attribute('src'), RELEASE + FILES['de'])

    def test_04_failure_keeps_download_links(self):
        self.page.locator('#rica-rico-start').click()
        self.page.wait_for_function("/nicht geladen|nicht starten/.test(document.getElementById('rica-rico-status').textContent)")
        self.assertEqual(self.page.locator('#rica-rico-kapitel6 .film-links a').count(), 2)

    def test_05_mobile_width(self):
        self.page.set_viewport_size({'width': 390, 'height': 844})
        self.assertTrue(self.page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'))
        box = self.player.bounding_box()
        self.assertLessEqual(box['width'], 390)
        self.assertGreater(box['width'], 250)

    def test_06_no_javascript_fallback(self):
        context = self.browser.new_context(java_script_enabled=False)
        try:
            page = context.new_page()
            page.goto(self.origin + '/philosophy.html#rica-rico-kapitel6')
            self.assertEqual(page.locator('#rica-rico-player').get_attribute('src'), RELEASE + FILES['de'])
            self.assertEqual(page.locator('#rica-rico-kapitel6 .film-links a').count(), 2)
            self.assertIn('Ohne JavaScript', page.locator('#rica-rico-kapitel6 noscript').inner_text())
        finally:
            context.close()

    def test_07_volume_and_fullscreen(self):
        self.player.evaluate('(v) => { v.volume = 0.4; v.muted = true; }')
        self.assertAlmostEqual(self.player.evaluate('(v) => v.volume'), 0.4)
        self.assertTrue(self.player.evaluate('(v) => v.muted'))
        self.player.evaluate('(v) => v.requestFullscreen()')
        self.assertTrue(self.page.evaluate('document.fullscreenElement === document.getElementById("rica-rico-player")'))
        self.page.evaluate('document.exitFullscreen()')

    @unittest.skipUnless(MEDIA, 'Set RICA_MEDIA_DIR for original-media playback')
    def test_08_actual_playback_both_originals(self):
        self.allow_original_media()
        for language in ('de', 'en'):
            self.select(language)
            self.page.locator('#rica-rico-start').click()
            self.page.wait_for_function("document.getElementById('rica-rico-player').currentTime > 0.1", timeout=30000)
            metadata = self.player.evaluate('(v) => ({width: v.videoWidth, height: v.videoHeight, duration: v.duration, error: v.error?.code, frames: v.getVideoPlaybackQuality().totalVideoFrames})')
            self.assertEqual((metadata['width'], metadata['height']), (1920, 1080))
            self.assertAlmostEqual(metadata['duration'], 596.04, places=1)
            self.assertIsNone(metadata.get('error'))
            self.assertGreater(metadata['frames'], 0)
            self.player.evaluate('(v) => v.pause()')

    @unittest.skipUnless(MEDIA, 'Set RICA_MEDIA_DIR for actual position transfer')
    def test_09_paused_language_switch_retains_position(self):
        self.allow_original_media()
        self.page.locator('#rica-rico-start').click()
        self.page.wait_for_function("document.getElementById('rica-rico-player').currentTime > 0.1")
        self.player.evaluate('(v) => { v.pause(); v.currentTime = 45; }')
        self.page.wait_for_function("!document.getElementById('rica-rico-player').seeking")
        self.select('en')
        self.assertTrue(self.player.evaluate('(v) => v.paused'))
        self.page.locator('#rica-rico-start').click()
        self.page.wait_for_function("document.getElementById('rica-rico-player').currentTime >= 45", timeout=30000)
        self.assertLess(self.player.evaluate('(v) => v.currentTime'), 50)
        self.player.evaluate('(v) => v.pause()')


if __name__ == '__main__':
    unittest.main(verbosity=2)
