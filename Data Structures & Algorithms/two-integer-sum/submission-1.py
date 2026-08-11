class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
        for i ,num in enumerate(nums):
           last_digit = target-nums[i]

           if last_digit in dict:
              return[dict[last_digit],i]

           dict[num] =i

      