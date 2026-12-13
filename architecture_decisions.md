# Santorini AI: Problems Faced, Approaches Taken, Other Possible Approaches

A short technical overview of the decisions behind the code. For each topic: **the problem**, **what we chose and why**, and **what else could have been done**. This is an overview for the team, not the final report.

## 1. Search (`ai/minimax.py`)

**Move application: make/undo instead of copying the state**
- *Problem:* minimax tries thousands of moves per turn. Copying the whole state for each one is slow.
- *Chosen:* `State.make(move)` changes the state in place and returns `(source, previous_winner)`. `State.undo(move, info)` restores it exactly. Nothing is copied during search.
- *Alternative:* an immutable state where every move returns a new state. Simpler to reason about, but slower and heavier on memory.

**Alpha-beta pruning, with a plain minimax kept for comparison**
- *Problem:* plain minimax visits every node, so depth is limited.
- *Chosen:* alpha-beta in `minimax()`, plus `minimax_plain()` kept on purpose. `tests/compare_search.py` shows both pick the **same move** while alpha-beta visits far fewer nodes. This is the proof for the report.
- *Alternative:* negamax (one function instead of separate max and min branches). We kept explicit max and min branches because they follow the lecture structure and are easier to explain.

**`player` is fixed for the whole search**
- *Problem:* in the usual two-function style the evaluated side flips at every level, which is easy to get wrong.
- *Chosen:* `player` is the side we search for and never changes. The code checks `state.turn == player` to choose between maximizing and minimizing, and all scores are from that player's point of view.

**Move ordering (optional, toggled from the menu)**
- *Problem:* alpha-beta prunes more when good moves are tried first.
- *Chosen:* sort moves by `destination height * 10 + center value`. It is cheap and uses data we already have. `tests/compare_ordering.py` shows the same move in all 6 test positions, with node counts off vs on.
- *Alternative:* sort by a full evaluation of each child (stronger ordering, but each sort costs a lot), killer moves, or history heuristic.

**Forced and terminal cases inside `State`**
- `moves()` returns **only the winning moves if any exist**, so the search never wastes time on anything else when a win is available.
- No legal moves means a loss for the player to move (`get_winner`, and the `not moves` branch in `minimax`).

**Search depth**
- Benchmarked depths 2 to 4 on three positions (`tests/benchmark.py`). Depth 4 takes roughly 1.5 to 6 seconds, which we judged acceptable, so **depth 4 is the maximum** in the menu. Depth 3 is the default. "Easy" is depth 1, because even depth 2 was too strong for a human player in our tests.

**Not built, and why**
- **Transposition table and Zobrist hashing:** the benchmark showed depth 4 is already fast enough. The `zobrist_hash` field stays in `State` as a placeholder (always 0), and `TranspositionTable` stays in the class diagram in case we need it later.
- **Iterative deepening (`IterativeDeepeningAgent`):** not built, to avoid extra code with no benefit at our depths. The UML decision (keep it or remove it) is still open.

## 2. Heuristic evaluation (`ai/evaluation.py`)

**Problem:** at the depth limit we have no winner, so we need a number that says who is ahead.

**Chosen:** four terms, each computed as *my value minus the opponent's value*, combined with weights:

| Term | What it measures |
|---|---|
| height | sum of the heights our workers stand on |
| center | closeness of our workers to the center of the board |
| mobility | number of cells our workers can step to |
| threat | number of height-3 cells our workers (standing on height 2 or more) could step onto |

A finished game returns `+WIN_SCORE` or `-WIN_SCORE` (10000), which is larger than anything the weights can produce.

**Weight tuning (`optimization/tournament.py`)**
- *Problem:* the weights were guesses. We wanted to test them instead of trusting them.
- *Approach:* a tournament of random weight sets against the baseline agent: 40 candidates (`Random(42)`), height fixed at 10, center 0 to 10, mobility 0 to 5, threat 0 to 100. Each candidate played 20 games (10 openings, both seats) at depth 3. Fitness was `(wins + 0.5 * draws) / games`.
- *Pilot finding:* mobility values of 9 to 10 lost almost everything, so the mobility range was cut to 0 to 5.
- *First result:* the best candidate (center 6, mobility 0, threat 27) scored 12-8, and four more scored 11-9. Low threat (under about 30) and mobility 4 to 5 did poorly.
- *Re-test on fresh openings:* the 5 finalists were played again against the baseline on openings that were not used in the tuning run (seeds 10 to 49, 80 games each). All scored about 0.34, clearly **worse than the baseline**. The earlier 0.55 to 0.6 was selection luck from picking the best of 40 on only 20 games.
- *Conclusion:* **we keep the original weights** (height 10, center 3, mobility 2, threat 50). This is a useful result for the report: it shows why a tuning run needs a separate re-test.
- *Alternatives:* grid search, hill climbing, a genetic algorithm, or many more games per candidate.

**Future work: dynamic weights by game phase**
- Center and mobility matter early, height and threat matter late. We did not implement it for lack of time, but it is the most promising improvement.

## 3. Agents and placement (`ai/agents.py`)

- **Placement phase:** players choose their worker cells one at a time (player 0, 1, 0, 1). The `State` is built once from the four chosen cells (`create_state`), so `State` itself stays untouched.
- **Random start placement (AI vs AI only):** the start screen has a toggle that is enabled only when both seats are AI. When it is on, `GameLoop` picks each of the four starting cells with `random.choice` instead of calling the agent's `choose_placement`, so AI vs AI games start from varied positions.
- **`choose_placement` lives in the abstract `Agent`.** The AI picks the free cell with the highest center value. There is no `HumanAgent`: a human seat is `None` and the GUI handles human input.
- **`choose_move` copies the state first**, so the real game state is never touched by the search.
- **Stats per agent:** `nodes` counts the whole game, `last_nodes` and `last_time` count only the last move. The GUI table needs the last-move numbers.
- **`make_agent(kind, depth, ordering, heuristic)`** is a factory, so the menu only passes plain choices.

## 4. Threading (`ai/worker.py`)

**Problem:** a depth 3 to 4 search blocks the window if it runs in the GUI thread.

**Chosen:** a **thread** with a `queue.Queue`. The GUI calls `start(agent, state)`, then `poll()` on every tick. The state is copied before the thread starts.
- **Job id:** every job gets a number. `poll()` ignores results with an old number, so `cancel()` (restart or back to menu in the middle of a search) can never leak an old game's move into the new game.
- **Thread vs process:** a process avoids the GIL but needs pickling the state and agent, and costs more startup time. We judged it too much work and possibly slower overall for searches this short.
- **GIL side effect:** the Python search thread can still make the GUI stutter. Two cheap fixes: `sys.setswitchinterval(0.001)` in `main.py`, and redrawing only when something changed (see section 6).

## 5. Game loop (`controller/game_loop.py`)

- **`tick()` called by the GUI timer** (every 50 ms), instead of the loop running by itself. The same loop therefore works in the terminal tests and in the GUI.
- **Seats list:** `None` is a human, anything else is an agent. Player 0 always moves first, and the order of the seats list decides who that is (the menu's seat order).
- **Human input returns True or False** (`human_place`, `human_move`), so wrong clicks are refused without exceptions. The loop checks the phase, whose turn it is, and the legality of the move.
- **A human move arrives complete:** `Move` is a `NamedTuple` with `build` included, so the GUI collects worker, destination and build before calling `human_move`.
- **Stats rows are recorded before the move is made**, because `state.turn` changes after `make`.
- **Human moves are recorded too:** `record_stats` accepts `None` for a human seat (name "Human", depth/ordering/heuristic "-", nodes/time zero), so the table logs every move in the game, not only AI moves.
- **Dropped: minimum AI thinking time.** It would make AI replies feel smoother, but it slows every AI vs AI terminal test and needs extra "held move" state, which is fragile. AI replies stay instant.

## 6. GUI (`gui/`)

**2D vs 3D**
- The TA preferred 3D. We chose a **tkinter Canvas isometric (2.5D)** view, because real 3D (a game engine or OpenGL) was too much to learn in the time available. Pygame or Streamlit were also considered and rejected, to avoid rebuilding the GUI.

**Isometric drawing**
- `cell_to_screen` maps (row, column) to pixels, and `screen_to_cell` is its inverse. Each tower level is a block with a lighter top and two shaded sides, and a dome is drawn from layered ovals.

**Tall towers hid their neighbours (clicking problem)**
- *Problem:* full-size 3-level towers covered parts of neighbouring tiles, leaving a few pixels to click.
- *Chosen:* shrink each level (`LEVEL_SCALE` = 1.0, 0.75, 0.5), which changes both footprint and thickness. Highlight outlines are drawn inset so the options (cyan) and the chosen cells (orange) never overlap.
- *Alternative:* tag each drawn polygon with its cell and let tkinter report which item was clicked. We kept this as a backup, but the shrunken towers made clicking clear enough, so we did not need it.

**Three clicks for a move (`gui/move_selector.py`)**
- Worker, then destination, then build. A winning move has no build, so it completes in **two** clicks. `Escape` cancels the selection.

**Redrawing only when needed**
- `update()` builds a small snapshot (phase, taken cells, heights, occupancy, selected worker and destination, status text) and redraws only when it changed. This removes constant flicker and saves CPU for the search thread.

**Click feedback**
- A rejected click now shows a short status message for 1.5 seconds (wrong worker, unavailable cell, illegal build, or clicking during the AI's turn), instead of silently doing nothing. The message is part of the snapshot, so it follows the same redraw-on-change rule.

**Stats panel**
- A table **under** the board (not on the right, because it has 9 columns): nodes, time, nodes/s, depth, ordering and move, plus a summary line per player. It is the run-time analysis we need for AI vs AI comparisons.

**Dropped on purpose:** blurring the board behind the selection (too hard in tkinter), polishing the worker pawns like the dome (extra drawing maths that would be hard to defend in the discussion).

## 7. Testing approach

- **No unittest framework:** plain scripts that print results, so each output can be compared with what we expected by hand.
- Scripts are grouped by purpose: correctness (`test_alphabeta`, `test_gameLoop`, `test_move_selector`, `test_worker`), performance (`benchmark`), and comparisons for the report (`compare_search`, `compare_ordering`, `compare_seats`, `count_pruned`).
- **`compare_seats`** plays Minimax vs Alpha-Beta at the same depth and heuristic with the same 10 openings, once per seat order, and reports a paired table. Because the two agents pick the same moves, the winner follows the **seat**, not the algorithm; over both seat orders each agent ends at 50%. It is also direct evidence that Alpha-Beta reaches the same decision with far fewer nodes.
- **Pruned-branches counter:** `minimax()` counts the sibling moves skipped at every cutoff, verified by `tests/count_pruned.py`. Showing it as a column in the GUI table is left for later.

## 8. Known issues and limitations

- **Restart during a search:** pressing `r` while the AI is mid-search sometimes (about 1 in 10) leaks the old search's node count into the new game's stats table. The move itself never leaks (the job id protects it). It only affects the table, so we accepted it.
- **Human vs Human:** the menu allows it, and the status text falls back to neutral "Player A / Player B" messages.
- **Fixed depth only:** no time limit, so deep searches at depth 4 can take several seconds in busy positions.

## 9. Future work

- Dynamic weights by game phase (section 2).
- Iterative deepening with a time limit, plus a transposition table with Zobrist hashing.
- A pruned-branches column in the stats panel.
- A real 3D view, if time allows.