import random
import unittest
from bt import execute
from reference import reference
from visualizer import render

class Differential(unittest.TestCase):
    def test_random(self):
        rng=random.Random(42)
        def tree(d):
            if d<2 and rng.random()<.5:
                return {"kind":rng.choice(["sequence","fallback"]),"children":[tree(d+1),tree(d+1)]}
            k=rng.choice(["condition","action","set","success","failure"])
            return {"kind":k,"arg":rng.randint(1,4) if k=="action" else rng.randrange(4)}
        for i in range(100):
            t=tree(0); ticks=[[rng.randrange(2) for _ in range(4)] for _ in range(5)]
            with self.subTest(i=i): self.assertEqual(execute(t,ticks),reference(t,ticks))
    def test_visualizer(self):
        t={"kind":"sequence","children":[{"kind":"failure"},{"kind":"success"}]}
        report=render(t,execute(t,[[0]*4]))
        self.assertIn("NOT TICKED",report)
        self.assertIn("FAILURE",report)
