"""Runtime configuration for GreenVLA inference integration."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class RuntimeSettings(BaseSettings):
    """Environment-driven settings with conservative local defaults."""

    model_config = SettingsConfigDict(env_prefix="GEN1_", env_file=".env", extra="ignore")

    policy_host: str = "127.0.0.1"
    policy_port: int = Field(default=8999, ge=1, le=65535)
    checkpoint: str = "SberRoboticsCenter/GreenVLA-5b-base-stride-1"
    device: str = "cuda:0"
    data_config_name: str = "bridge"
    inference_timeout_seconds: float = Field(default=60.0, gt=0)
    max_message_bytes: int = Field(default=16_777_216, ge=1024)
