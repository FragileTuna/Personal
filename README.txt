CHECKERS BOT USING MIN-MAX AND ALPHA BETA PRUNING

You have max player and min player. Given current board state, we view all possible moves and their resulting board configuration.
Each path will lead to states 1, 0, or -1, where 1 is max player wins, 0 is a draw, and -1 is min player wins. Max player intends to play the move that leads to the maximum possible score for themselves and the min player intends to the find the move that leads to the minimum possible score for the max player. 

Alpha beta pruning's role is to speed up the search process by eleminating branches of moves which won't affect the final result. Basically results that are less than the maximum already explored result for max and less than the best already explored result for min are eleminated.

RL or deep learning can improve the algorithm by learning which branches are most optimal through repetitive play. RL is best for real time desision making when put in unusual positions. 