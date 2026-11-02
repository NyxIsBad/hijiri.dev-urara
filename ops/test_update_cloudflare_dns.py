import contextlib
import io
import json
import os
import pathlib
import runpy
import unittest
from unittest.mock import patch


SCRIPT = pathlib.Path(__file__).with_name('update_cloudflare_dns.py')
ZONE_ID = 'a' * 32
RECORD_ID = 'b' * 32


class UpdaterTests(unittest.TestCase):
    def run_updater(self, current_ip='160.39.29.85', proxied=False, public_ip='160.39.29.85', records=None, api_success=True):
        record = {
            'id': RECORD_ID,
            'type': 'A',
            'name': 'hijiri.dev',
            'content': current_ip,
            'proxied': proxied,
        }
        records = [record] if records is None else records
        updates = []

        def urlopen(request, timeout):
            if isinstance(request, str):
                return io.BytesIO(public_ip.encode())
            if request.get_method() == 'GET':
                return io.BytesIO(json.dumps({'success': api_success, 'result': records}).encode())
            updates.append(json.loads(request.data))
            return io.BytesIO(json.dumps({'success': api_success, 'result': {'content': updates[-1]['content']}}).encode())

        stderr = io.StringIO()
        code = 0
        environment = {'CLOUDFLARE_ZONE_ID': ZONE_ID, 'CLOUDFLARE_API_TOKEN': 'test-token'}
        with patch.dict(os.environ, environment), patch('urllib.request.urlopen', side_effect=urlopen), contextlib.redirect_stderr(stderr):
            try:
                runpy.run_path(str(SCRIPT))
            except SystemExit as error:
                code = error.code
        return code, stderr.getvalue(), updates

    def test_same_ip_does_not_update(self):
        code, message, updates = self.run_updater()
        self.assertEqual((code, message, updates), (0, '', []))

    def test_changed_ip_updates_only_content(self):
        code, message, updates = self.run_updater(current_ip='160.39.29.84')
        self.assertEqual((code, message, updates), (0, '', [{'content': '160.39.29.85'}]))

    def test_proxied_record_is_rejected(self):
        code, message, updates = self.run_updater(proxied=True)
        self.assertEqual((code, message, updates), (1, 'unexpected dns record\n', []))

    def test_missing_record_is_rejected(self):
        code, message, updates = self.run_updater(records=[])
        self.assertEqual((code, message, updates), (1, 'unexpected dns record\n', []))

    def test_invalid_public_ip_is_rejected(self):
        code, message, updates = self.run_updater(public_ip='invalid')
        self.assertEqual((code, message, updates), (1, 'unable to detect public ip\n', []))

    def test_api_failure_is_reported(self):
        code, message, updates = self.run_updater(api_success=False)
        self.assertEqual((code, message, updates), (1, 'cloudflare api fail\n', []))


if __name__ == '__main__':
    unittest.main()
