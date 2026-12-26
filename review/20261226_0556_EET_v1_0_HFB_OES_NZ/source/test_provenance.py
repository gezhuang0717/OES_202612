"""Offline regression and intentional failure tests for the table audit."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import check_tables as checks


class AuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report, cls.h17, cls.beta, cls.h24, cls.web, cls.ame, cls.legacy = checks.run()

    def test_numeric_controls(self):
        expected = json.loads((checks.ROOT / 'controls/validation.json').read_text())
        self.assertEqual(self.report, expected)
        self.assertEqual(self.h17[50,50], -55240)
        self.assertEqual(self.web[50,50], -56870)
        self.assertNotIn((105,150), self.h17)
        self.assertEqual(self.h17[81,191], 349750)
        self.assertEqual(self.h24[108,188] - self.web[108,188], -4090)
        self.assertTrue(all(round(b*100) / 100 == b for b in self.beta.values()))

    def test_legacy_identification(self):
        self.assertEqual(len(self.legacy), 9985)
        for z,n,a,m,t,x,d,b,q in self.legacy:
            self.assertEqual(z+n,a)
            self.assertEqual(t, 'HFB24_8392' if z<110 else 'HFB27_RIPL4')
            self.assertEqual(m-x,d)
            self.assertLessEqual(abs(d),5)
            self.assertEqual(b,q)

    def test_sentinel_and_duplicate_rejected(self):
        with self.assertRaises(AssertionError):
            checks.kev(1e99)
        with self.assertRaises(AssertionError):
            checks.add({(8,8):10},(8,8),1)

    def test_corruption_rejected(self):
        manifest = (checks.ROOT/'table_sources.json').read_bytes()
        first = json.loads(manifest)[0]['file']
        orig = (checks.ROOT/first).read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'table_sources.json').write_bytes(manifest)
            (root/first).write_bytes(bytes([orig[0]^1])+orig[1:])
            with patch.object(checks,'ROOT',root):
                with self.assertRaisesRegex(AssertionError,first):
                    checks.file_checks()

    def test_historical_samples(self):
        self.assertEqual(len(self.ame[2003]),2149)
        self.assertEqual(len(self.ame[2012]),2353)
        self.assertEqual(checks.stats(self.ame[2003],self.h17)['n'],2149)
        self.assertEqual(checks.stats(self.ame[2012],self.h24)['n'],2353)


if __name__ == '__main__':
    unittest.main()
