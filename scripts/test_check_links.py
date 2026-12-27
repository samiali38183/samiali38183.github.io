"""Regression coverage for live links to pages outside the seed list."""
import contextlib
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import io
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

import check_links


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


class LiveLinksTest(unittest.TestCase):
    def check_fragment(self, fragment, target, readme=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for page in ('projects', 'projects/tripline', 'projects/sinkline',
                         'projects/kevgate', 'projects/kevgate-admit', 'projects/fuzzdiff',
                         'projects/kev-risk-prioritization', 'experience', 'about', 'resume', 'evidence'):
                (root / page).mkdir(parents=True, exist_ok=True)
                (root / page / 'index.html').write_text('<h1>Page</h1>', encoding='utf-8')
            (root / '404.html').write_text('Not found', encoding='utf-8')
            (root / 'index.html').write_text(f'<a href="/evidence#{fragment}">Result</a>', encoding='utf-8')
            (root / 'evidence' / 'index.html').write_text(target, encoding='utf-8')
            with ThreadingHTTPServer(('127.0.0.1', 0), partial(QuietHandler, directory=directory)) as server:
                thread = threading.Thread(target=server.serve_forever)
                thread.start()
                base = f'http://127.0.0.1:{server.server_port}'
                argv = ['check_links.py', base]
                if readme is not None:
                    (root / 'README.md').write_text(readme.replace('BASE', base), encoding='utf-8')
                    argv.append(f'{base}/README.md')
                try:
                    output = io.StringIO()
                    with patch.object(sys, 'argv', argv), contextlib.redirect_stdout(output):
                        result = check_links.main()
                    return result, output.getvalue()
                finally:
                    server.shutdown()
                    thread.join()

    def test_live_link_checks_target_after_redirect(self):
        code, output = self.check_fragment('saved%2Dresult', '<h2 id="saved-result">Result</h2>')
        self.assertEqual(code, 0, output)

    def test_http_200_does_not_hide_missing_fragment(self):
        code, output = self.check_fragment('missing', '<h2 id="other">Other</h2>')
        self.assertEqual(code, 1, output)
        self.assertIn('anchor #missing not found', output)

    def test_readme_links_check_anchors_on_the_site(self):
        page = '<h2 id="saved">Result</h2>'
        code, output = self.check_fragment('saved', page, '[a](BASE/evidence/#saved) <a href="BASE/evidence/#saved">b</a>')
        self.assertEqual(code, 0, output)
        code, output = self.check_fragment('saved', page, '[a](BASE/evidence/#gone).')
        self.assertEqual(code, 1, output)
        self.assertIn('/README: ', output)
        self.assertIn('anchor #gone not found', output)

    def test_readme_without_links_is_a_problem(self):
        code, output = self.check_fragment('saved', '<h2 id="saved">Result</h2>', 'nothing here')
        self.assertEqual(code, 1, output)
        self.assertIn('no links found', output)


if __name__ == '__main__':
    unittest.main()
