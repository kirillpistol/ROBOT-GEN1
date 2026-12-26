"""Model adapter tests that do not download checkpoints or fake inference."""

import unittest

from robot_gen1.model import GreenVlaModel


class GreenVlaModelTest(unittest.TestCase):
    def test_predict_requires_loaded_model(self) -> None:
        model = GreenVlaModel("checkpoint", "bridge", "cpu")
        with self.assertRaisesRegex(RuntimeError, "Model is not loaded"):
            model.predict({})


if __name__ == "__main__":
    unittest.main()
