def game_status(board: list, size: int, k: int) -> dict:
    # 1. Find legal moves quickly
    legal_moves = [i for i, cell in enumerate(board) if cell == 0]
    
    winner = None
    
    # We keep track of consecutive stones ending at the current cell
    # For each cell, we track: [Horizontal, Vertical, Diag-DownRight, Diag-DownLeft]
    streaks = [[0] * 4 for _ in range(len(board))]
    
    for r in range(size):
        for c in range(size):
            idx = r * size + c
            player = board[idx]
            
            if player == 0:
                continue
                
            # Check Horizontal (needs left neighbor)
            if c > 0 and board[idx - 1] == player:
                streaks[idx][0] = streaks[idx - 1][0] + 1
            else:
                streaks[idx][0] = 1
                
            # Check Vertical (needs top neighbor)
            if r > 0 and board[idx - size] == player:
                streaks[idx][1] = streaks[idx - size][1] + 1
            else:
                streaks[idx][1] = 1
                
            # Check Diagonal Down-Right (needs top-left neighbor)
            if r > 0 and c > 0 and board[idx - size - 1] == player:
                streaks[idx][2] = streaks[idx - size - 1][2] + 1
            else:
                streaks[idx][2] = 1
                
            # Check Diagonal Down-Left (needs top-right neighbor)
            if r > 0 and c < size - 1 and board[idx - size + 1] == player:
                streaks[idx][3] = streaks[idx - size + 1][3] + 1
            else:
                streaks[idx][3] = 1
            
            # If any streak reaches 'k', we have a winner!
            if max(streaks[idx]) >= k:
                winner = player
                break # Stop checking immediately
                
        if winner is not None:
            break
            
    # 2. Handle game over states
    if winner is not None:
        legal_moves = [] # Game over, no more moves
    elif not legal_moves:
        winner = 0 # Board full, no winner = Draw

    return {"legal_moves": legal_moves, "winner": winner}