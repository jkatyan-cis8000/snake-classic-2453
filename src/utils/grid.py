"""Grid-related utility functions."""

from src.types.game import Position


def is_valid_position(pos: Position, size: tuple[int, int]) -> bool:
    """Check if position is within board bounds."""
    rows, cols = size
    return 0 <= pos.row < rows and 0 <= pos.col < cols


def positions_equal(a: Position, b: Position) -> bool:
    """Check if two positions are equal."""
    return a.row == b.row and a.col == b.col
