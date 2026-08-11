class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        p = 0
        lst = []
        
        if len(word1) == len (word2):
            while p < len(word1) :
                lst.append(word1[p])
                lst.append(word2[p])
                p+=1
            s = "".join(lst)
            return s
        elif len(word1) > len(word2) :
            while  p < len(word2) :
                lst.append(word1[p])
                lst.append(word2[p])
                p+=1
            lst.append(word1[p:])          
            s = "".join(lst)
            return s
        else :
            while  p < len(word1) :
                lst.append(word1[p])
                lst.append(word2[p])
                p+=1
            lst.append(word2[p:]) 
            s = "".join(lst) 
            return s
         


        