def game_status(board: list, size: int, k: int) -> dict:
    # 1. Find all legal moves (empty cells with value 0)
    legal_moves = [i for i, cell in enumerate(board) if cell == 0]
    
    # 2. Check for a winner
    winner = None
    
    # Directions: Right, Down, Down-Right, Down-Left
    # (dr, dc) represents change in row and column
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    
    for r in range(size):
        for c in range(size):
            # Get the value of the starting cell
            player = board[r * size + c]
            
            # We only care about cells with a stone (1 or -1)
            if player != 0:
                # Check each of the 4 directions
                for dr, dc in directions:
                    count = 1
                    # Look k-1 steps ahead in this direction
                    for step in range(1, k):
                        nr = r + dr * step
                        nc = c + dc * step
                        
                        # Check if the next cell is within board boundaries
                        if 0 <= nr < size and 0 <= nc < size:
                            # If it matches the player's stone, increment count
                            if board[nr * size + nc] == player:
                                count += 1
                            else:
                                break # Chain broken
                        else:
                            break # Out of bounds
                    
                    # If we found 'k' in a row, set the winner and stop checking
                    if count == k:
                        winner = player
                        break
            
            # Early exit if a winner is already found
            if winner is not None:
                break
        if winner is not None:
            break
            
    # 3. Determine draw or ongoing game
    if winner is None:
        if len(legal_moves) == 0:
            winner = 0 # Board is full, no winner = Draw
        # else winner remains None (Game is still going)

    # 4. If the game is over, there are no legal moves
    if winner is not None:
        legal_moves = []

    # 5. Return the dictionary
    return {"legal_moves": legal_moves, "winner": winner}