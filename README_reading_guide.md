# Santorini AI: Reading Guide

A short guide for anyone who wants to read the code. It tells you **what to open, in which order, and what to keep in mind**. The reasons behind each design choice are in the other README.

## What this project is

A Python Santorini game on a 5x5 board with an AI opponent. The AI uses **Minimax**, **Alpha-Beta pruning** and a **heuristic evaluation**. The GUI is isometric (2.5D) and built with tkinter.

Run it from the project root:

```
python main.py
```

## Folder map

| Folder | Role |
|---|---|
| `core/` | The game rules only. No AI, no GUI. |
| `ai/` | Everything the AI needs: evaluation, search, agents, background thread. |
| `controller/` | The game loop that connects players (human or AI) to the rules. |
| `gui/` | Everything drawn on screen and every click. |
| `tests/` | Test, benchmark and comparison scripts. |
| `optimization/` | The tournament script used to tune the heuristic weights. |
| `main.py` | The only file in the root. It starts everything. |

## Recommended reading order

Read bottom-up: the rules first, then the AI, then the glue, then the screen. Each file only depends on the ones above it in this list.

1. **`core/game.py`**: the `Move` tuple, the `State` class (`moves`, `make`, `undo`, `get_winner`, `copy`) and the placement helpers.
2. **`ai/evaluation.py`**: four heuristics (height, center, mobility, threat) combined by `evaluate()` with `WEIGHTS`.
3. **`ai/minimax.py`**: plain minimax, alpha-beta, move ordering and `find_best_move`.
4. **`ai/agents.py`**: `RandomAgent`, `MinimaxAgent`, `AlphaBetaAgent` and the `make_agent` factory.
5. **`ai/worker.py`**: runs the AI search in a background thread so the window does not freeze.
6. **`controller/game_loop.py`**: the placement phase and the play phase, driven by `tick()`.
7. **`gui/board_view.py`**: the isometric drawing (tiles, towers, domes, workers, highlights).
8. **`gui/move_selector.py`**: turns the human's three clicks (worker, destination, build) into one `Move`.
9. **`gui/window.py`**, **`gui/start_screen.py`**, **`gui/stats_panel.py`**: the game window, the menu and the per-move statistics table.
10. **`main.py`**: shows how all the pieces are connected.

## What to keep in mind while reading

- **A `Move` is `(worker, destination, build)`.** `build == -1` means the move wins the game (the worker climbs to level 3, so there is nothing left to build).
- **`State.moves()` returns only the winning moves if any exist.** Otherwise it returns all normal moves.
- **Search uses `make` / `undo`, not copies.** `make` returns the info that `undo` needs to restore the state exactly. This is what keeps the search fast.
- **`player` in `minimax` never changes during one search.** It is the side we are evaluating for. The code checks `state.turn == player` to decide whether to maximize or minimize.
- **Scores are always from the point of view of `player`.** Positive means good for the AI, negative means good for the opponent.
- **A seat equal to `None` means a human.** `seats = [None, AlphaBetaAgent(3)]` is human (player 0) against the AI (player 1). Player 0 always moves first.
- **AI vs AI can start randomly.** The start screen's "Random start placement" toggle is enabled only when both seats are AI; it makes `GameLoop` choose all four starting cells at random instead of using `choose_placement`.
- **The AI never touches the real board.** The agent and the worker thread both work on a copy of the state.
- **The GUI calls `game_loop.tick()` every 50 ms.** All the game progress happens inside `tick()`. The GUI only draws and forwards clicks.
- **Cells are numbered 0 to 24**, row by row (`cell = row * 5 + column`). Names on screen go from A1 to E5.
- **The heuristic weights live in one place**: `WEIGHTS` in `ai/evaluation.py`. They were tuned with `optimization/tournament.py`.

## How to run the scripts

Run them from the project root, as modules, so the imports resolve:

```
python -m tests.test_alphabeta      # AlphaBeta vs a random player, from both seats
python -m tests.benchmark           # search time by depth and position
python -m tests.compare_search      # plain minimax vs alpha-beta (nodes visited)
python -m tests.compare_ordering    # alpha-beta with move ordering off vs on
python -m tests.compare_seats       # minimax vs alpha-beta, both seat orders (slow)
python -m tests.test_gameLoop       # game loop checks: placement, play, human input
python -m optimization.tournament   # weight tuning (slow)
```

## Good first questions to ask yourself

- Why does alpha-beta visit far fewer nodes than plain minimax and still pick the same move?
- Why does the game loop never wait for the AI, and how does the thread hand its move back?
- Why does the click selector need three clicks for a normal move but only two for a winning one?