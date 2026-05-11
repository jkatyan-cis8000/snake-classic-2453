"""Game logic for Snake game."""

import random

from src.config import DEFAULT_BOARD_CONFIG
from src.types.game import Direction, Food, Position, Snake
from src.utils.grid import is_valid_position, positions_equal


def move_snake(snake: Snake, direction: Direction) -> Snake:
    """Move the snake in the given direction."""
    head = snake.body[0]
    new_head = Position(row=head.row, col=head.col)

    if direction == Direction.UP:
        new_head.row -= 1
    elif direction == Direction.DOWN:
        new_head.row += 1
    elif direction == Direction.LEFT:
        new_head.col -= 1
    elif direction == Direction.RIGHT:
        new_head.col += 1

    new_body = [new_head] + snake.body[:-1]
    return Snake(body=new_body, direction=direction)


def check_collision(snake: Snake, board: tuple[int, int]) -> bool:
    """Check if the snake collides with walls or itself."""
    head = snake.body[0]

    # Wall collision
    if not is_valid_position(head, board):
        return True

    # Self collision (head hits body)
    for segment in snake.body[1:]:
        if positions_equal(head, segment):
            return True

    return False


def eat_food(snake: Snake, food: Food) -> tuple[Snake, bool]:
    """Check if snake eats food. Returns (new_snake, ate)."""
    head = snake.body[0]
    if positions_equal(head, food.position):
        new_body = [head] + snake.body
        return Snake(body=new_body, direction=snake.direction), True
    return snake, False


def generate_food(occupied: set[Position]) -> Food:
    """Generate food at a random unoccupied position."""
    rows, cols = DEFAULT_BOARD_CONFIG.rows, DEFAULT_BOARD_CONFIG.cols

    while True:
        row = random.randint(0, rows - 1)
        col = random.randint(0, cols - 1)
        pos = Position(row=row, col=col)
        if pos not in occupied:
            return Food(position=pos)
