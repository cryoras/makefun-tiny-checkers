# Tiny Checkers Engine

A checkers engine (English draughts) in 4,072 bytes of Python 3.13 stdlib,
for the make.fun bounty "The strongest checkers engine in 4 KB of Python".

Bitboard negamax with alpha-beta, iterative deepening, a transposition
table, capture-only quiescence, and move ordering (TT move, captures,
crowning, killers). Evaluation: material (man 100, king 145), piece-square
terms, and a trade term that grows as pieces leave the board. Search runs
to a fixed node budget, never to a clock, so every move is a deterministic
function of the position, the game history, and the trial seed.

## Credits

Design informed by the house engines published in the bounty kit and by
checkers-lite (github.com/ljiang9/checkers-lite, MIT), whose move
generator, evaluation shape, and alpha-beta search the house baseline
ports. This engine is an independent implementation written for this
bounty; its piece-square values and search parameters are its own.

## License

MIT, see LICENSE.
