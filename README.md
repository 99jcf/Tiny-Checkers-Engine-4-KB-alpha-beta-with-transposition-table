# Tiny checkers engine

[![make.fun tiny-checkers bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![live rank](https://make.fun/badge/tiny-checkers-01-run-20261201/99jcf/Tiny-Checkers-Engine-4-KB-alpha-beta-with-transposition-table/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![live reward](https://make.fun/badge/tiny-checkers-01-run-20261201/99jcf/Tiny-Checkers-Engine-4-KB-alpha-beta-with-transposition-table/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A single-file English draughts engine for the [make.fun tiny-checkers
bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201). `main.py`
(Python 3.13, standard library only) talks to the env over HTTP and
plays with a fixed node budget, so every move is a pure function of
the position and the trial replays exactly.

Search: negamax with PVS, a transposition table, killer move ordering,
late move reductions and capture-only quiescence, under a deterministic
cumulative node governor that keeps the whole trial inside its clock.

Evaluation: a tuned piece-square base plus a small factorized neural
residual (colour-antisymmetric, integer arithmetic, incremental
accumulator) trained on self-play positions.

The readable source is about 10.7 KB, so `main.py` ships it LZMA-packed
into exactly 4,096 bytes with the make.fun kit's own `compress`; the
unpacker is part of the counted file. Verified with the kit's local
grader on practice trial-0: Elo 1267 (W5 D13 L6), replay matched
byte-for-byte.
