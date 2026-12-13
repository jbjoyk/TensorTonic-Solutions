## Why the rules come first

Monte Carlo tree search and AlphaZero know nothing about a game except its rules. The search calls the move generator at every node it expands and the end-of-game check at every node it reaches, so a single rule bug sends wrong values through the whole tree.

## The terminal value

When the game is over, the search does not need a guess, because it knows the result exactly. That exact value is what lets search fix the mistakes of an untrained network near the end of the game.