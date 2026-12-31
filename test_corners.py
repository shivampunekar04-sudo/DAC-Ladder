import unittest
from corners import limits
from sensitivity import replacements,step
from mismatch import draw


class Extremes(unittest.TestCase):
    def test_discrete(self):
        d = list(limits(6,2))
        self.assertEqual(len(d),4096)
        self.assertEqual(sum(x<-1 for x in d),438)

    def test_repair(self):
        p = draw(8,1,107)
        i,delta = max(replacements(p),key=lambda pair:pair[1])
        self.assertEqual(i,7)
        self.assertLess(step(p),0)
        self.assertGreater(step(p)+delta,0)
