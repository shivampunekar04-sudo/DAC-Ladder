from pathlib import Path
import subprocess
import sys
import unittest


class Reports(unittest.TestCase):
    def test_reproduce(self):
        for script,fixture in [('sweep','sweep'),('export','example')]:
            data = subprocess.check_output([sys.executable,script+'.py'],text=True)
            self.assertEqual(data,Path(fixture+'.csv').read_text())

    def test_invalid_bits(self):
        result = subprocess.run([sys.executable,'export.py','--bits','13'],capture_output=True)
        self.assertEqual(result.returncode,2)
