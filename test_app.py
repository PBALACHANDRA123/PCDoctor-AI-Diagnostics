from app import *
import unittest
class Tests(unittest.TestCase):
 def test_shape(self): self.assertEqual(samples(10,1).shape,(10,3))
 def test_reproducible(self): self.assertTrue(np.array_equal(samples(10,1),samples(10,1)))
 def test_detection(self):
  b=benchmark(); self.assertGreater(b['fault_recall'],.9); self.assertGreater(b['normal_specificity'],.85)
