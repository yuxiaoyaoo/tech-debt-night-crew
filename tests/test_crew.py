import os, sys, tempfile, unittest
os.environ['SONAR']='0'
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
import crew
class T(unittest.TestCase):
    def test_ranking(self): self.assertEqual(crew.scout_issues()[0]["severity"], "MAJOR")
    def test_checkpoint(self):
        with tempfile.TemporaryDirectory() as d:
            crew.STATE = Path(d) / "state.json"
            crew.save_state({"done": {"K": {"result": "committed"}}})
            self.assertEqual(crew.load_state()["done"]["K"]["result"], "committed")
