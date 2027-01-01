"""
This was a hard question at the beginning. I had to sneek peek at the answer to get some hints. But I think I should have seen clearly when it says minimum number of words within the transformation sequence, it should cearly have rung to me that this is shortest distanc from the beginword to endword and since the edges are unweighted, there is some bfs to be used here. 

The first thing I have to do is to make the graph. this is not a grid, so the structure that can work here is the adj list.

I can represent each word with a 26 character array. Then just do an AND and if the answer the answer is len(word) - 1, then they are neighbrous. put those into the adjc list.

But then this will be O(n squared)
Then i can run BFS from the begin workd

or do meet in the middle.
"""



class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return 0

        def neighbour(word):
            res = []
            for i in range(len(word)):
                for c in range(97, 123):
                    if chr(c) == word[i]:
                        continue
                    nei = word[:i] + chr(c) + word[i+1:]
                    if nei in wordSet:
                        res.append(nei)
            return res


        
        beginQ, endQ = deque(), deque()

        beginQ.append(beginWord)
        endQ.append(endWord)

        visited1 = {beginWord}
        visited2 = {endWord}
        
     

        res = 1
        while beginQ and endQ:
            for _ in range(len(beginQ)):
                word1 = beginQ.popleft()
                if word1 in visited2:
                    return res
                    
                neighbours = neighbour(word1)
                for nei in neighbours:
                    if nei not in visited1:
                        beginQ.append(nei)
                        visited1.add(nei)
            res+=1
            for _ in range(len(endQ)):
                word2 = endQ.popleft()
                if word2 in visited1:
                    return res

                neighbours = neighbour(word2)
                for nei in neighbours:
                    if nei not in visited2:
                        endQ.append(nei)
                        visited2.add(nei)
            res+=1
        return 0
            
            


        