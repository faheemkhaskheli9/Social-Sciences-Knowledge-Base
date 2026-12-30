import subprocess, sys, unittest
from pathlib import Path
from kb import records,search,ROOT
class TestKB(unittest.TestCase):
    def test_index(self):
        seen=set()
        for r in records():
            self.assertNotIn(r["id"],seen);seen.add(r["id"])
            self.assertTrue((ROOT/r["path"]).is_file())
            self.assertTrue(r["sources"])
            self.assertIn("## Limitations",(ROOT/r["path"]).read_text())
            self.assertEqual(r["status"],"draft")
            self.assertIn(r["path"],(ROOT/"INDEX.md").read_text())
    def test_search(self):
        self.assertEqual(search("zzzznonexistent"),[])
        for r in records(): self.assertTrue(search(r["title"]))
    def test_simulations(self):
        for f in (ROOT/"simulations").glob("*.py"):
            subprocess.run([sys.executable,str(f)],check=True,timeout=20)
if __name__=="__main__": unittest.main()
