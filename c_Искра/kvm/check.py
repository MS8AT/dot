"""Offline unit checks. No server, files, credentials, or real input required."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from panel import Field


class TestTurns(unittest.TestCase):
    def setUp(self):
        self.now = 100
        self.f = Field(clock=lambda: self.now)

    def step(self, who, action, code=200, **args):
        if action not in ("status", "stop"):
            args.setdefault("turn", self.f.turn)
        result, data = self.f.process(who, {"action": action, **args})
        self.assertEqual(result, code, (action, data.get("error")))
        self.assertNotIn(self.f.keys["moroz"], str(data))
        self.assertNotIn(self.f.keys["sneg"], str(data))
        return data["state"]

    def test_grant_pass_and_release(self):
        self.step("human", "grant", role="moroz")
        self.step("moroz", "press")
        self.step("moroz", "scroll", direction="down")
        self.assertEqual(self.f.row, 12)
        self.step("moroz", "pass")
        self.step("moroz", "press", 409)
        self.step("sneg", "scroll", direction="up")
        self.step("sneg", "release")
        self.assertEqual((self.f.row, self.f.presses, self.f.owner), (11, 1, "human"))

    def test_no_old_press_after_regrant(self):
        old = self.step("human", "grant", role="sneg")
        self.step("human", "stop")
        self.step("human", "stop")
        self.step("sneg", "resume", 409)
        self.step("human", "resume")
        self.step("human", "grant", role="sneg")
        self.step("sneg", "press", 409, turn=old["turn"])
        self.assertEqual(self.f.presses, 0)

    def test_timeout_without_visible_panel(self):
        self.step("human", "grant", role="moroz")
        self.now += 6
        self.step("moroz", "press", 409)
        self.assertEqual(self.f.owner, "human")

    def test_hard_limit(self):
        self.step("human", "grant", role="sneg")
        for _ in range(60):
            self.now += 1
            self.step("human", "status")
        self.step("sneg", "press", 409)
        self.assertEqual(self.f.owner, "human")

    @patch("panel.Thread")
    def test_demo_has_exclusive_control(self, _):
        self.step("human", "demo")
        self.step("moroz", "pass", 409)
        self.step("human", "take")
        self.assertIsNone(self.f.demo)
        self.assertEqual(self.f.owner, "human")

    def test_explicit_commands(self):
        self.step("human", "press", 400, extra=True)
        self.step("human", "grant", 400, role="unknown")
        self.step("human", "move", 400, x=True, y=1)
        self.step("human", "move", 400, x=1, y=101)
        self.step("human", "move", x=15, y=20)
        self.step("human", "grant", role="moroz")
        self.step("sneg", "move", 409, x=10, y=50)
        self.step("moroz", "grant", 409, role="sneg")
        self.assertEqual((self.f.x, self.f.y), (15, 20))


if __name__ == "__main__":
    unittest.main()
