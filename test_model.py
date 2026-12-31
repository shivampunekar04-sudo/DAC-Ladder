import unittest
from ladder import solve, ideal
from transfer import curve, errors
from mismatch import draw


class Model(unittest.TestCase):
    def test_ideal(self):
        for n in range(2,13):
            for k,v in enumerate(curve(ideal(n))):
                self.assertAlmostEqual(v,3.3*k/2**n)

    def test_loaded(self):
        for k in range(256):
            self.assertAlmostEqual(solve(ideal(8),k,load=10000),1.65*k/256)

    def test_superposition(self):
        p = draw(8,5,42)
        for k,v in enumerate(curve(p)):
            self.assertAlmostEqual(v,solve(p,k))

    def test_limits(self):
        for bad in [0,-1,float('nan'),float('inf')]:
            self.assertRaises(ValueError,solve,ideal(4),0,load=bad)
        self.assertRaises(ValueError,solve,ideal(4),16)
        self.assertRaises(ValueError,draw,8,100,1)

    def test_endpoint(self):
        self.assertEqual(errors([2,5,4,8]),([0,.5,-1,0],[.5,-1.5,1]))
