# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

### src/types/
- `__init__.py`: Exports all types for the layer
- `game.py`: Game-related types (Direction, Position, Snake, Food, GameState)
- `settings.py`: Configuration types (Difficulty, BoardConfig)

### src/config/
- `__init__.py`: Exports configuration constants
- `settings.py`: Default configuration values (board size, speeds, etc.)

### src/service/
- `__init__.py`: Exports service layer
- `game.py`: Game logic (move snake, check collisions, eat food, score)

### src/runtime/
- `__init__.py`: Exports runtime entry point
- `main.py`: Game loop, event processing, orchestration

### src/ui/
- `__init__.py`: Exports UI components
- `renderer.py`: Terminal rendering (draw board, snake, food, score)

### src/runtime/
- Input parsing is embedded in runtime/main.py (`_get_direction_input`)

### src/utils/
- `__init__.py`: Exports utility functions
- `grid.py`: Grid-related helpers (valid position, neighbors)

## Interfaces

### Types Layer
- `Direction`: Enum (UP, DOWN, LEFT, RIGHT)
- `Position`: dataclass (row: int, col: int)
- `Snake`: dataclass (body: list[Position], direction: Direction)
- `Food`: dataclass (position: Position)
- `GameState`: Enum (RUNNING, GAME_OVER, PAUSED)
- `Difficulty`: Enum (EASY, MEDIUM, HARD) with speed config

### Service Layer
- `move_snake(snake, direction) -> Snake`: Returns new snake position
- `check_collision(snake, board_size) -> bool`: True if collision detected
- `eat_food(snake, food) -> tuple[Snake, bool]`: Returns new snake and ate flag
- `generate_food(occupied: set[Position]) -> Food`: Random food placement

### Runtime Layer
- `run_game(difficulty) -> None`: Main entry point, initializes game state and runs loop
- `_game_loop(stdscr, difficulty) -> None`: Game loop with curses wrapper
- `_get_direction_input(stdscr) -> Direction | None`: Parse keyboard input
- `_process_input(current, new) -> Direction`: Handle direction changes with collision prevention

### UI Layer
- `render(board, snake, food, score, difficulty) -> None`: Draw frame
- `get_direction_input() -> Direction`: Parse user input

### Utils Layer
- `is_valid_position(pos, size) -> bool`: Check bounds
- `positions_equal(a, b) -> bool`: Position equality

## Shared Data Structures

### Position
```python
@dataclass
class Position:
    row: int
    col: int
```

### Snake
```python
@dataclass
class Snake:
    body: list[Position]  # Head is body[0]
    direction: Direction  # Current movement direction
```

### Game State
```python
@dataclass
class GameContext:
    snake: Snake
    food: Food
    score: int
    state: GameState
    difficulty: Difficulty
    board_size: tuple[int, int]  # (rows, cols)
```

## External Dependencies

- **curses** (stdlib): Terminal UI rendering and input handling
- **random** (stdlib): Food position generation
