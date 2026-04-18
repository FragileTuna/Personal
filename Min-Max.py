import copy

EMPTY = 0
P1 = 1 # player 1
P2 = -1 # player 2
KING = 2 # worth 2 points
# should there be P2 King value?

# Board is 8x8 grid
# ■ □ ■ □ ■ □ ■ □
# □ ■ □ ■ □ ■ □ ■
# ■ □ ■ □ ■ □ ■ □
# □ ■ □ ■ □ ■ □ ■
# ■ □ ■ □ ■ □ ■ □
# □ ■ □ ■ □ ■ □ ■
# ■ □ ■ □ ■ □ ■ □
# □ ■ □ ■ □ ■ □ ■

DIRECTIONS = {
    P1: [(1, -1), (1, 1)],
    P2: [(-1, -1), (-1, 1)]
}