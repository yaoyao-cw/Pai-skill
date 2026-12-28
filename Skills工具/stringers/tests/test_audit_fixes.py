"""Regression tests for the cold-start audit fixes. Standard library only."""
import os
import re
import subprocess
import sys
import unittest

from test_preflight import PreflightCase, expo_app

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, 'skills', 'stringers')
RENDER = os.path.join(SKILL, 'scripts', 'render-aso.py')


class TestSkillDescription(unittest.TestCase):
    def test_description_fits_the_1024_char_limit(self):
        with open(os.path.join(SKILL, 'SKILL.md'), encoding='utf-8') as f:
            desc = re.search(r'^description: "(.*)"$', f.read(), re.M).group(1)
        self.assertLessEqual(len(desc), 1024)


class TestPreflightAuditFixes(PreflightCase):
    def test_openai_npm_package_is_an_ai_provider(self):
        for line in ("import OpenAI from 'openai';", 'const OpenAI = require("openai");'):
            with self.subTest(line=line):
                self.flagged(self.scan(expo_app({'src/ai.ts': line + '\n'})), 'IOS-AI-001', file='src/ai.ts', line=1)

    def test_client_api_folder_is_scanned(self):
        r = self.scan(expo_app({'api/client.ts': "export const BASE = 'http://localhost:3000';\n"}))
        self.flagged(r, 'IOS-BUILD-001', file='api/client.ts', line=1)


class TestRenderAso(unittest.TestCase):
    def test_compiles_and_prints_help(self):
        with open(RENDER, encoding='utf-8') as f:
            compile(f.read(), RENDER, 'exec')
        out = subprocess.run([sys.executable, RENDER, '--help'], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn('1290x2796', out.stdout)
        self.assertTrue(os.access(RENDER, os.X_OK))


if __name__ == '__main__':
    unittest.main()
