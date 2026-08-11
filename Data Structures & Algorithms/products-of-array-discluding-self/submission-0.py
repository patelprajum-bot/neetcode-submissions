import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        list1 = []
        list2 = []
        for i in range(len(nums)):
            if i != len(nums)-1:
                 product1 = math.prod(nums[i+1:],start =1)
                 product2 =( math.prod(list1,start=1))*product1
                 list1.append(nums[i])
                 list2.append(product2)
            else:
                product2 = math.prod(list1,start=1)
                list2.append(product2)
        return list2