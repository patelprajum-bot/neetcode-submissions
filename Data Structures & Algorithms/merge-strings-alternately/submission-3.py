class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        p = 0
        lst = []
        while p  < len(word1) and  p < len(word2):
            lst.append(word1[p])
            lst.append(word2[p])
            p+=1
        lst.append(word1[p:]) 
        lst.append(word2[p:]) 
        return "".join(lst)
        
       