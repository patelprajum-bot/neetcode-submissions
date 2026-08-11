class Solution:
    def isPalindrome(self, s: str) -> bool:
        p  =  "".join(i.lower() for i in s if i.isalnum())
        p1 = 0
        p2 = len(p)-1

        while p1 <p2:
            if p[p1] != p[p2]:
               return False
            p1 +=1
            p2 -=1
            
        return True


        
            
        
        