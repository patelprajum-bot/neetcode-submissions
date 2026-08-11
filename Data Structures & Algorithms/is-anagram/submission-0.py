class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_dict = {}
        if len(s) != len(t):
            return False

        else:
            
            for i  in s:
                count_dict[i] = s.count(i)
            
            
            for i  in t:
                if i not in s:
                    return False
                elif t.count(i) !=  count_dict[i]:
                    return False
            return True    


