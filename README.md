# Tiny checkers engine

A single-file English draughts engine for the make.fun tiny-checkers
bounty. `main.py` (Python 3.13, standard library only) talks to the env
over HTTP and plays with a fixed node budget: iterative-deepening
alpha-beta search, a transposition table, and capture quiescence, so
every move is a pure function of the position and the trial replays
exactly. Evaluation is material plus advancement, centre and back-rank
terms, with an endgame amplification of the lead.
