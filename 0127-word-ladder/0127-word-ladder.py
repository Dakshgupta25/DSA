class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):
        """
        :type beginWord: str
        :type endWord: str
        :type wordList: List[str]
        :rtype: int
        """
        if beginWord==endWord or endWord not in wordList:
            return 0
        dic=set(wordList)
        queue=deque([(beginWord,1)])
        while queue:
            word,n=queue.popleft()
            
            for i in range(len(word)):
                for j in range(97,123):
                    cur= word[:i]+chr(j)+word[i+1:]
                    if cur==endWord:
                        return n+1
                    if cur in dic:
                        queue.append((cur,n+1))
                        dic.remove(cur)
        return 0

                    
            

