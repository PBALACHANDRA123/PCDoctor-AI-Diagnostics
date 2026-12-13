import unittest
from pcdoctor import summarize

def scenario(key,value):
    def check(self):
        data=dict(cpu=0,memory=0,disk=0)
        data[key]=value
        if not 0<=value<=100:
            with self.assertRaises(ValueError):
                summarize(data)
        else:
            self.assertEqual(summarize(data)[key]["review"],value>=90)
    return check

class SnapshotTests(unittest.TestCase):
    pass
for metric in ["cpu","disk","memory"]:
    for i,x in enumerate([-1,0,1,50,89,89.99,90,99,100,101]):
        setattr(SnapshotTests,f"test_{metric}_{i}",scenario(metric,x))

class Temperature(unittest.TestCase):
    def test_no_sensor(self):
        from pcdoctor import hottest
        self.assertIsNone(hottest(object()))
    def test_highest(self):
        from pcdoctor import hottest
        from types import SimpleNamespace as N
        self.assertEqual(hottest(N(sensors_temperatures=lambda:{"cpu":[N(current=40),N(current=51)]})),51)
