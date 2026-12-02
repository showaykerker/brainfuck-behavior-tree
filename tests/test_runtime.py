import unittest
from bt import execute

class RuntimeTests(unittest.TestCase):
    def test_countdown(self):
        tree={"kind":"sequence","children":[{"kind":"condition","arg":0},{"kind":"action","arg":2}]}
        result=execute(tree,[[1,0,0,0]]*3)
        self.assertEqual([f["trace"] for f in result], [[(1,1),(2,3),(0,3)],[(1,1),(2,1),(0,1)],[(1,1),(2,3),(0,3)]])
    def test_short_circuit(self):
        tree={"kind":"sequence","children":[{"kind":"failure"},{"kind":"set","arg":0}]}
        self.assertEqual(execute(tree,[[0]*4]),[{"trace":[(1,2),(0,2)],"blackboard":[0]*4}])
    def test_fallback(self):
        tree={"kind":"fallback","children":[{"kind":"failure"},{"kind":"set","arg":2}]}
        self.assertEqual(execute(tree,[[0]*4]),[{"trace":[(1,2),(2,1),(0,1)],"blackboard":[0,0,1,0]}])
