"""Game loop and event processing for Snake game."""

import curses
import random
import time

from src.config import DIFFICULTY_SETTINGS, DEFAULT_BOARD_CONFIG, Difficulty
from src.service.game import check_collision, eat_food, generate_food, move_snake
from src.types.game import Direction, Food, GameState, Position, Snake
from src.ui.renderer import render


def _get_direction_input(stdscr) -> Direction | None:
    """Parse keyboard input for direction control."""
    key = stdscr.getch()
    if key == curses.KEY_UP:
        return Direction.UP
    elif key == curses.KEY_DOWN:
        return Direction.DOWN
    elif key == curses.KEY_LEFT:
        return Direction.LEFT
    elif key == curses.KEY_RIGHT:
        return Direction.RIGHT
    elif key in (ord("q"), ord("Q")):
        return None
    return None


def _process_input(
    current_direction: Direction, new_direction: Direction | None
) -> Direction:
    """Process direction input with collision prevention."""
    if new_direction is None:
        return current_direction

    opposites = {
        Direction.UP: Direction.DOWN,
        Direction.DOWN: Direction.UP,
        Direction.LEFT: Direction.RIGHT,
        Direction.RIGHT: Direction.LEFT,
    }

    if new_direction != opposites.get(current_direction):
        return new_direction
    return current_direction


def _game_loop(stdscr, difficulty: Difficulty = Difficulty.MEDIUM) -> None:
    """Main game loop."""
    board = DEFAULT_BOARD_CONFIG.rows, DEFAULT_BOARD_CONFIG.cols
    diff_config = DIFFICULTY_SETTINGS[difficulty]

    center_row = board[0] // 2
    center_col = board[1] // 2
    snake = Snake(
        body=[Position(row=center_row, col=center_col)],
        direction=Direction.RIGHT,
    )

    food = generate_food({pos for pos in snake.body})
    score = 0
    state = GameState.RUNNING

    while state == GameState.RUNNING:
        render(stdscr, board, snake, food, score, difficulty, state)

        new_dir = _get_direction_input(stdscr)
        if new_dir is None:
            break

        snake.direction = _process_input(snake.direction, new_dir)

        snake = move_snake(snake, snake.direction)

        if check_collision(snake, board):
            state = GameState.GAME_OVER
            continue

        snake, ate = eat_food(snake, food)
        if ate:
            score += 1
            food = generate_food({pos for pos in snake.body})

        time.sleep(diff_config.speed / 1000)


def run_game(difficulty: Difficulty = Difficulty.MEDIUM) -> None:
    """Entry point for the Snake game."""
    curses.wrapper(lambda stdscr: _game_loop(stdscr, difficulty))
