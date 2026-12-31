import unittest
from compensate import table
from transfer import curve
from mismatch import draw


class Calibration(unittest.TestCase):
    def test_nearest(self):
        y = curve(draw(8,1,107))
        codes = table(y)
        self.assertEqual(len(set(codes)),254)
        for i,k in enumerate(codes):
            target = 3.3*i/256
            self.assertEqual(abs(y[k]-target),min(abs(v-target) for v in y))
        self.assertEqual([y[k] for k in codes],sorted(y[k] for k in codes))

    def test_identity(self):
        self.assertEqual(table([0,1,2,3],4),list(range(4)))
