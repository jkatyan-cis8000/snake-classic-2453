"""Terminal rendering for Snake game."""

import curses

from src.config import DIFFICULTY_SETTINGS, BoardConfig, Difficulty
from src.types.game import Food, GameState, Snake
from src.utils.grid import is_valid_position


def _init_colors() -> None:
    """Initialize color pairs for rendering."""
    curses.start_color()
    curses.init_pair(1, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)


def render(
    stdscr,
    board: tuple[int, int],
    snake: Snake,
    food: Food,
    score: int,
    difficulty: Difficulty,
    state: GameState,
) -> None:
    """Draw the game frame."""
    stdscr.clear()

    rows, cols = board

    if state == GameState.GAME_OVER:
        _draw_game_over(stdscr, score, rows, cols)
        stdscr.refresh()
        return

    _init_colors()

    _draw_border(stdscr, rows, cols)
    _draw_snake(stdscr, snake)
    _draw_food(stdscr, food)
    _draw_score(stdscr, score, difficulty)
    _draw_game_state(stdscr, state)

    stdscr.refresh()


def _draw_border(stdscr, rows: int, cols: int) -> None:
    """Draw board border."""
    color = curses.color_pair(1)
    for r in range(rows):
        stdscr.addstr(r, 0, "|", color)
        stdscr.addstr(r, cols - 1, "|", color)
    for c in range(cols):
        stdscr.addstr(0, c, "-", color)
        stdscr.addstr(rows - 1, c, "-", color)


def _draw_snake(stdscr, snake: Snake) -> None:
    """Draw snake body."""
    color = curses.color_pair(1)
    for i, pos in enumerate(snake.body):
        if i == 0:
            stdscr.addstr(pos.row, pos.col, "O", color)
        else:
            stdscr.addstr(pos.row, pos.col, "o", color)


def _draw_food(stdscr, food: Food) -> None:
    """Draw food item."""
    color = curses.color_pair(2)
    stdscr.addstr(food.position.row, food.position.col, "*", color)


def _draw_score(stdscr, score: int, difficulty: Difficulty) -> None:
    """Draw score display."""
    color = curses.color_pair(3)
    diff_config = DIFFICULTY_SETTINGS[difficulty]
    stdscr.addstr(0, 2, f"Score: {score}", color)
    stdscr.addstr(0, 12, f"Speed: {diff_config.speed}ms", color)


def _draw_game_state(stdscr, state: GameState) -> None:
    """Draw game state indicator."""
    color = curses.color_pair(3)
    if state == GameState.PAUSED:
        stdscr.addstr(1, 2, "PAUSED", color)
    elif state == GameState.RUNNING:
        stdscr.addstr(1, 2, "RUNNING", color)


def _draw_game_over(stdscr, score: int, rows: int, cols: int) -> None:
    """Draw game over screen."""
    color = curses.color_pair(2)
    center_y = rows // 2
    stdscr.addstr(center_y - 1, (cols - 10) // 2, "GAME OVER", color)
    stdscr.addstr(center_y, (cols - len(f"Score: {score}")) // 2, f"Score: {score}", color)
    stdscr.addstr(center_y + 1, (cols - 14) // 2, "Press Q to quit", color)
