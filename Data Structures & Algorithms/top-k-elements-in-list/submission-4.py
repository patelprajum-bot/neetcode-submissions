class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict_num = {}
        for i in  nums:
           dict_num[i] = dict_num.get(i,0)+1
        sort_dict = sorted(dict_num.items(),key = lambda x:x[1],reverse= True)
        new_lst = []
        for key in range(k):
          new_lst.append(sort_dict[key][0])

        return new_lst
            
        
          
        

