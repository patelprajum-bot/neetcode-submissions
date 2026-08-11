class Solution:

    def encode(self, strs: List[str]) -> str:
        # for i in strs:
        #   str = ((''.join(len(i))).join(i)).join('#')
        string = ""
        for i in strs:
            string += str(len(i))+"#"+i
        return string

    def decode(self, s: str) -> List[str]:
        list1,i = [],0
        while i <len(s):
            j =i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])    
            list1.append(s[j+1:j+1+length])
            i=j+1+length
        return list1
        # #str= "3ram#4shyam#5keshav#"
        # for i in str:
        #     pass 
        #     for k in range(i):# by appling this lines it add a string in our list
        #         s.append(k)
        #         i = i+1# by applinf this it jump the index of i in str
        # return s    
