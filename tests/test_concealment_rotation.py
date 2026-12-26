"""Readiness checks in the shipped Concealment rotation."""

import json
import unittest
from pathlib import Path
from types import SimpleNamespace

from src.swtorsim.requirements import check_ability_cooldown


class ConcealmentRotationTests(unittest.TestCase):
    def test_experimental_stim_accepts_backstab_at_and_after_cooldown(self):
        root = Path(__file__).resolve().parents[1]
        path = root / "data/rotations/operative/concealment/Concealment_Rotation.json"
        rotation = json.loads(path.read_text(encoding="utf-8"))
        stim = next(step for step in rotation["weave"] if step["ability_id"] == "experimental_stim")
        rule = stim["rules"]["ability_cooldown"]
        caster = SimpleNamespace(cooldowns={"Backstab": 10.0}, ability_db={})

        # A weave can be evaluated between GCDs after the cooldown has expired.
        for now, ready in ((9.8, False), (10.0, True), (10.2, True)):
            with self.subTest(now=now):
                sim = SimpleNamespace(current_time=now)
                self.assertEqual(check_ability_cooldown(rule, caster, None, sim), ready)
