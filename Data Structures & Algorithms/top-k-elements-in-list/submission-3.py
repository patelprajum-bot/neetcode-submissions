class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict_num =  {}
        for i in  nums:
            dict_num[i] = dict_num.get(i,0) +1

           
        sorted_dict = sorted(dict_num.items(),key = lambda x:x[1],reverse = True)
        lst =[]
        for key in range(k):
          lst.append(sorted_dict[key][0])    

        return lst