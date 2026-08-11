class Solution:
    def isPalindrome(self, s: str) -> bool:
        p  =  "".join(i.lower() for i in s if i.isalnum())
        #yha hm s main se only alaphabatic word aur number ko filter kar rhe hai .
        #  'isalnum' yha yh check akrta hai ki jis s pr hm operation kar rhe hai ki kiya vo number  ya alpha.. hai ydi ncondition true ho jati ahi to unko ek nai 'p
        #s main store karega  
        p1 = 0
        p2 = len(p)-1

        while p1 <p2:
            if p[p1] != p[p2]:
               return False
            p1 +=1
            p2 -=1
            
        return True


        
            
        
        