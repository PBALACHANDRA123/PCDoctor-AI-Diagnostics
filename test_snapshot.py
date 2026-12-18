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

class CommandLine(unittest.TestCase):
    def test_refuses_without_consent(self):
        import contextlib, io
        from pcdoctor import main
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as caught:
            main([])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("--consent", stderr.getvalue())

    def test_consent_writes_the_report(self):
        import json, tempfile, os
        from pcdoctor import main
        with tempfile.TemporaryDirectory() as folder:
            target = os.path.join(folder, "report.json")
            main(["--consent", "--output", target])
            report = json.load(open(target))
        self.assertEqual(set(report) & {"cpu", "memory", "disk"}, {"cpu", "memory", "disk"})
        for key in ("cpu", "memory", "disk"):
            self.assertIsInstance(report[key]["percent"], (int, float))
            self.assertIsInstance(report[key]["review"], bool)
