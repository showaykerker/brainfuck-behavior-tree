import random
import unittest
from bt import execute, encode, run
from reference import reference
from visualizer import render

class Differential(unittest.TestCase):
    def check_tree(self,t,ticks):
        self.assertEqual(execute(t,ticks),reference(t,ticks))

    def test_random(self):
        rng=random.Random(42)
        def tree(d):
            if d<4 and rng.random()<.45:
                return {"kind":rng.choice(["sequence","fallback"]),"children":[tree(d+1),tree(d+1)]}
            k=rng.choice(["condition","action","set","clear","success","failure"])
            return {"kind":k,"arg":rng.randint(1,5) if k=="action" else rng.randrange(4)}
        for i in range(100):
            t=tree(0); ticks=[[rng.randrange(3) for _ in range(4)] for _ in range(5)]
            with self.subTest(i=i): self.check_tree(t,ticks)

    def test_persistence_visualizer(self):
        t={"kind":"fallback","children":[{"kind":"condition","arg":0},{"kind":"set","arg":0}]}
        ticks=[[0]*4,[2]*4,[0,2,2,2]]
        self.check_tree(t,ticks)
        frames=execute(t,ticks)
        self.assertEqual(frames[1]["trace"],[(1,1),(0,1)])
        self.assertEqual(frames[1]["blackboard"],[1,0,0,0])
        report=render(t,frames)
        self.assertIn("NOT TICKED",report)
        self.assertIn("Tick 3",report)

    def test_full_depth(self):
        def make(d):
            return {"kind":"sequence","children":[make(d-1),make(d-1)]} if d else {"kind":"success"}
        self.check_tree(make(4),[[2]*4])
        self.assertEqual(len(execute(make(4),[[2]*4])[0]["trace"]),31)
        with self.assertRaises(ValueError): encode(make(5),[[2]*4])

    def test_interpreter(self):
        self.assertEqual(run("+++++[>+++++++++++++<-]>.",b""),b"A")
        self.assertEqual(run("-.+.",b""),bytes([255,0]))
