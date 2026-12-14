"""Storyboard Prompt Kit: one idea -> reference-locked shots -> copy-ready prompts."""

from .core import (
    MAX_SHOT_SECONDS,
    SCHEMA_VERSION,
    Shot,
    Storyboard,
    beat_sequence,
    build_storyboard,
    recovery_playbook,
)
from .presets import GENRES, RECOVERY, TOOL_PRESETS

__all__ = [
    "MAX_SHOT_SECONDS",
    "SCHEMA_VERSION",
    "Shot",
    "Storyboard",
    "beat_sequence",
    "build_storyboard",
    "recovery_playbook",
    "GENRES",
    "RECOVERY",
    "TOOL_PRESETS",
]
__version__ = "0.2.0"
