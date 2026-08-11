class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for i in  strs:
            sort_str = ''.join(sorted(i))

            if sort_str  not in dict:
              dict[sort_str] =[]

            dict[sort_str].append(i) 

        return list(dict.values())
        