"""Keyboard input parser using curses."""

import curses
from src.types.game import Direction


def parse_input(key: int) -> Direction | None:
    """Parse keyboard input into a direction or None."""
    if key == curses.KEY_UP:
        return Direction.UP
    elif key == curses.KEY_DOWN:
        return Direction.DOWN
    elif key == curses.KEY_LEFT:
        return Direction.LEFT
    elif key == curses.KEY_RIGHT:
        return Direction.RIGHT
    return None
