from dataclasses import dataclass
from enum import Enum


class Direction(Enum):
    UP = "UP"
    DOWN = "DOWN"
    LEFT = "LEFT"
    RIGHT = "RIGHT"


@dataclass
class Position:
    row: int
    col: int


@dataclass
class Snake:
    body: list[Position]
    direction: Direction

    @staticmethod
    def _create_position(row: int, col: int) -> Position:
        """Create a Position for snake initialization."""
        return Position(row=row, col=col)


@dataclass
class Food:
    position: Position


class GameState(Enum):
    RUNNING = "RUNNING"
    GAME_OVER = "GAME_OVER"
    PAUSED = "PAUSED"
