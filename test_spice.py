from spice import deck
from ladder import ideal
import unittest


class Wiring(unittest.TestCase):
    def test_connections(self):
        for k in range(256):
            lines = list(deck(ideal(8),k))
            self.assertEqual(sum(s.startswith('R') for s in lines[2:]),16)
            bits = [s.split()[2]=='ref' for s in lines if s.startswith('Rb')]
            self.assertEqual(sum(b<<i for i,b in enumerate(bits)),k)
            self.assertIn('Rt n0 0 20000.0',lines)
