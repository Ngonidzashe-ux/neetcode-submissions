"""
Understand:
Capture all surrounded O regions
Input: A 2D matric with str elements
Constraints. Cannot capture the regions that are on the edge of the board
Edge cases: Emptry board, or one element that is either X or O

Match:
I think this is a reachability problem and shortest distance does not matter and therefore I can use either BFS or DFS.
The intuition here is to traverse the 4 edges of the board, if I find an O that is there, place it in the visited set and do the same for every o that is reachable from there. These are the capture regions that are not surrounded and therefore cant be captured.

After this, then iterate the whole board again and if you find an O that is not visited, then we can capture it and explore the neighbours.

Plan:
    Let visitDFS(r, c) = visit every capture region that is not surrounded
    captureDFS(r, c) = capture every capture region that is reachalbe 




"""



class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board:
            return
        
        def visitDFS(r, c):
            if (not (0 <= r < ROWS) or
                not (0 <= c < COLS) or
                (r, c) in visited or
                board[r][c] == "X"):
                return
            visited.add((r, c))

            for dr, dc in directions:
                newr, newc = r + dr, c + dc
                visitDFS(newr, newc)
            return

        def captureDFS(r, c):
            if (not (0 <= r < ROWS) or
                not (0 <= c < COLS) or
                (r, c) in visited or
                board[r][c] == "X"):
                return
            board[r][c] = "X"
            visited.add((r, c))
            for dr, dc in directions:
                newr, newc = r + dr, c + dc
                captureDFS(newr, newc)
            return

        ROWS = len(board)
        COLS = len(board[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        visited = set()
        for r in range(ROWS):
            if board[r][0] == "O":
                visitDFS(r, 0)
            if board[r][COLS - 1] == "O":
                visitDFS(r, COLS - 1)

        for c in range(COLS):
            if board[0][c] == "O":
                visitDFS(0, c)
            if board[ROWS - 1][c] == "O":
                visitDFS(ROWS - 1, c)
        print(visited)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O" and (r, c) not in visited:
                    captureDFS(r, c)
        
        