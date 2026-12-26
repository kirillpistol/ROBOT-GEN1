"""Configuration contract tests."""

import unittest

from robot_gen1.config import RuntimeSettings


class RuntimeSettingsTest(unittest.TestCase):
    def test_green_sim_default_port(self) -> None:
        settings = RuntimeSettings(_env_file=None)
        self.assertEqual(settings.policy_port, 8999)

    def test_default_checkpoint_is_official_greenvla(self) -> None:
        settings = RuntimeSettings(_env_file=None)
        self.assertEqual(settings.checkpoint, "SberRoboticsCenter/GreenVLA-5b-base-stride-1")

    def test_invalid_port_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            RuntimeSettings(policy_port=70000, _env_file=None)


if __name__ == "__main__":
    unittest.main()
