"""Engine construction shared by the service and the experiment runner."""

from typing import Any

from .base import BaseEngine
from .cloud_engine import create_mid_tier_engine, create_premium_engine
from .local_engine import OllamaEngine


def build_engines_from_config(config: dict[str, Any]) -> list[BaseEngine]:
    """Build the tiered engine list from a loaded config dict (see config.loader).

    Cloud tiers are only constructed when an api_key is present.
    """
    eng = config.get("engines", {})
    engines: list[BaseEngine] = []
    if eng.get("local", {}).get("enabled", True):
        engines.append(OllamaEngine(config=eng.get("local", {})))
    mid = eng.get("mid", {})
    if mid.get("enabled", True) and mid.get("api_key"):
        engines.append(create_mid_tier_engine(mid))
    premium = eng.get("premium", {})
    if premium.get("enabled", True) and premium.get("api_key"):
        engines.append(create_premium_engine(premium))
    return engines
