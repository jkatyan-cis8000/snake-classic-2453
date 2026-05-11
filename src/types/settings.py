from dataclasses import dataclass
from enum import Enum


class Difficulty(Enum):
    EASY = "EASY"
    MEDIUM = "MEDIUM"
    HARD = "HARD"


@dataclass
class DifficultyConfig:
    speed: int


DIFFICULTY_CONFIGS = {
    Difficulty.EASY: DifficultyConfig(speed=150),
    Difficulty.MEDIUM: DifficultyConfig(speed=100),
    Difficulty.HARD: DifficultyConfig(speed=50),
}
