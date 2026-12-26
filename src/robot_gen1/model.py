"""Lazy GreenVLA checkpoint loading using the upstream LeRobot factory."""

from __future__ import annotations

from typing import Any


class GreenVlaModel:
    """Load and run an official GreenVLA checkpoint without fallback mocks."""

    def __init__(self, checkpoint: str, data_config_name: str, device: str) -> None:
        self.checkpoint = checkpoint
        self.data_config_name = data_config_name
        self.device = device
        self.policy: Any = None
        self.input_transforms: Any = None
        self.output_transforms: Any = None

    def load(self) -> None:
        """Load checkpoint, transforms, and normalization stats from LeRobot."""
        try:
            from lerobot.common.policies.factory import load_pretrained_policy
        except ImportError as exc:
            raise RuntimeError(
                "GreenVLA/LeRobot is not installed. Follow the official GreenVLA setup first."
            ) from exc

        self.policy, self.input_transforms, self.output_transforms = load_pretrained_policy(
            self.checkpoint,
            data_config_name=self.data_config_name,
            config_overrides={"device": self.device},
        )

    def predict(self, observation: dict[str, Any]) -> Any:
        """Run inference on a preprocessed observation; no synthetic fallback."""
        if self.policy is None:
            raise RuntimeError("Model is not loaded. Call load() before predict().")
        transformed = self.input_transforms(observation)
        action = self.policy.select_action(transformed)
        return self.output_transforms(action)
