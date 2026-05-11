"""Default configuration values for Snake game."""

from dataclasses import dataclass
from enum import Enum


class Difficulty(Enum):
    """Game difficulty levels with speed settings."""
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


@dataclass
class BoardConfig:
    """Board configuration settings."""
    rows: int
    cols: int
    border: bool = True


@dataclass
class DifficultyConfig:
    """Difficulty level configuration."""
    speed: int  # milliseconds between frames
    score_multiplier: int


DIFFICULTY_SETTINGS = {
    Difficulty.EASY: DifficultyConfig(speed=150, score_multiplier=1),
    Difficulty.MEDIUM: DifficultyConfig(speed=100, score_multiplier=2),
    Difficulty.HARD: DifficultyConfig(speed=50, score_multiplier=3),
}

DEFAULT_BOARD_CONFIG = BoardConfig(rows=20, cols=40, border=True)
