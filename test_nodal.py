import unittest
from mismatch import draw
from transfer import curve
from nodal import voltage


class Circuit(unittest.TestCase):
    def test_kcl(self):
        for seed in (0,107,199):
            p = draw(8,1,seed)
            for load in (None,4700):
                for k,v in enumerate(curve(p,load=load)):
                    self.assertAlmostEqual(v,voltage(p,k,load),places=12)
