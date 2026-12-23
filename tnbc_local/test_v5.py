# ==============================================================================
# Project     : biomedical-agentic-rag-bedrock
# File        : tnbc_local/test_v5.py
# Author      : Md Tariqul Islam | Northeastern University
# Affiliation : SCIRED | Ada Forsyth Institute | University of Western Florida |
#               University of Arkansas for Medical Sciences
# ==============================================================================

import unittest
from unittest.mock import patch
from types import SimpleNamespace
import synthesis_v5 as v

class Test(unittest.TestCase):
    def setUp(self):
        self.rows = v.sources([], True)
        self.text = '\n'.join(f'[{k}] {body}' for k, (_, body) in self.rows.items())

    def test_valid(self):
        self.assertIn('Draft', v.check(self.text, self.rows))

    def test_invalid(self):
        for s in ['', '[A9] Unknown', '[T1] Missing splits', self.text.replace('0.369661','0.999')]:
            with self.assertRaises(ValueError):
                v.check(s, self.rows)

    def test_abstain(self):
        self.assertIn('Insufficient', v.check('INSUFFICIENT', self.rows))

    @patch('synthesis_v5.chat', side_effect=TimeoutError())
    def test_fallback(self, mock):
        result = v.answer('test', [], SimpleNamespace(compare=True, evidence_only=False, synth='test'))
        self.assertIn('Draft withheld', result)
        self.assertIn('0.369661', result)

    def test_isolation(self):
        self.assertEqual(v.sources([], False), {})
