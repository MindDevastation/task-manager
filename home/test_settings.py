"""Environment checks run in a fresh process to avoid cached settings."""
import os
import secrets
import subprocess
import sys
from unittest import TestCase


class ProductionConfigTests(TestCase):
    def run_settings(self, **overrides):
        env = {k: v for k, v in os.environ.items()
               if k not in ('APP_ENV', 'SECRET_KEY', 'ALLOWED_HOSTS', 'DEBUG',
                            'RENDER_EXTERNAL_HOSTNAME', 'TRUST_PROXY_SSL_HEADER')}
        env.update(APP_ENV='production', SECRET_KEY=secrets.token_urlsafe(48),
                   ALLOWED_HOSTS='example.test', DEBUG='true')
        env.update(overrides)
        return subprocess.run([sys.executable, '-c',
                               'from core import settings as s; '
                               'assert not s.DEBUG; assert s.SECURE_SSL_REDIRECT; '
                               'assert s.SESSION_COOKIE_SECURE and s.CSRF_COOKIE_SECURE; '
                               'assert s.EMAIL_BACKEND.endswith("dummy.EmailBackend")'],
                              env=env, capture_output=True, text=True)

    def test_production_rejects_missing_key(self):
        result = self.run_settings(SECRET_KEY='')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('strong SECRET_KEY', result.stderr)

    def test_production_rejects_wildcard_host(self):
        result = self.run_settings(ALLOWED_HOSTS='*')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('explicit ALLOWED_HOSTS', result.stderr)

    def test_valid_production_settings_disable_debug_and_secure_cookies(self):
        result = self.run_settings()
        self.assertEqual(result.returncode, 0, result.stderr)
