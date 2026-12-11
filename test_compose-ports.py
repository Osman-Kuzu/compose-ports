import subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_publish(self):
        text = "services:\n  web:\n    ports:\n      - 0.0.0.0:80:80\n"
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "compose.yml"
            p.write_text(text, encoding="utf-8")
            r = subprocess.run([sys.executable, "compose-ports.py", str(p)], capture_output=True, text=True, cwd=Path(__file__).parent)
        self.assertEqual(r.returncode, 1)
        self.assertIn("web:", r.stdout)
        self.assertIn("0.0.0.0:80:80", r.stdout)

if __name__ == "__main__":
    unittest.main()
