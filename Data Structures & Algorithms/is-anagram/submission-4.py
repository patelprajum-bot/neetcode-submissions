class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_dict = {}
        if len(s) != len(t):
            return False

        else:
            
            for i  in s:
                count_dict[i] = count_dict.get(i,0) + 1
            
            
            for i  in t:
                if i not in count_dict or count_dict[i] ==0:
                    return False
                count_dict[i]  -= 1  
            return True    


