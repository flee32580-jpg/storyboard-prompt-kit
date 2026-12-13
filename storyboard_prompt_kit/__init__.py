"""Storyboard Prompt Kit: one idea -> short shots -> copy-ready prompts."""

from .core import MAX_SHOT_SECONDS, Shot, Storyboard, build_storyboard

__all__ = ["MAX_SHOT_SECONDS", "Shot", "Storyboard", "build_storyboard"]
__version__ = "0.1.0"
