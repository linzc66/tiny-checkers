# Tiny Checkers

[![make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201/badge)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/bounty/tiny-checkers-01-run-20261201/rank)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/bounty/tiny-checkers-01-run-20261201/reward)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in under 4,096 bytes of Python.
Bitboard alpha-beta with a transposition table, capture quiescence and
PVS, under a fixed node budget per move (never a clock, so a replayed
trial plays the same moves). It plays the house ladder through the env
at MAKEFUN_ENV_URL.
