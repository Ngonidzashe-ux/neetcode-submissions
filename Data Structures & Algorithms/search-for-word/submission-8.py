"""
Maintain an index on the word so that we know the character we are looking for.
Maintain a set that tracks the positions on the board that we have been too
At the start, iterate through the board, until we find the starting character
    if the current position = word[index]
        then add the position to the set
        move the index to the next character in the word
        then for each direction:
            check if its okay to go there
            if there is a dead end
            pop that


"""


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS = len(board)
        COLS = len(board[0])
        directions = [[1,0], [-1,0], [0, 1], [0, -1]]
        visit = set()



        def dfs(r, c, index):
            if not (0 <= r < ROWS and 0 <= c < COLS):
                return False
            if (r, c) in visit:
                return False


            char = board[r][c]
            if char != word[index]:
                return False
            if index == len(word) - 1:
                return True
           

            visit.add((r, c))
            index += 1
            for dr, dc in directions:
                if dfs(r+dr, c+dc, index):
                    return True
            visit.remove((r, c))
            index -= 1
            return False

            
            
            

        
        for r in range(ROWS):
            for c in range(COLS):
                char = board[r][c]
                if char == word[0]:
                    if dfs(r, c, 0):
                        return True

        return False              



        