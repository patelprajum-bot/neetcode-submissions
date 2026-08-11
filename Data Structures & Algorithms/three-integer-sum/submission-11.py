class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        lst =[]
       
        nums.sort()
         #  for move the pointers we will sort this array
        for i in range(len(nums)-2):
            # handling the edge cases
            # in the last index we will can not  be define  left pointers  so  we use len(num)-2 
            if i > 0 and nums[i] == nums[i-1]:
                #  by doing this  it can not add dublicate in aur List  when  value of two nearby is same
                continue
                #  defining value of pointers
            left = i+1
            right = len(nums)-1
            while left <right :
                sum = nums[i]+nums[left]+ nums[right]
                if sum == 0:
                    lst.append([nums[i],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left < right and nums[left]== nums[left-1]:
                        #  by doing this  it can not add dublicate in aur List  when  value of two nearby left pointer is same 
                       left+=1
                    while left<right and nums[right]== nums[right+1]:
                        #  by doing this  it can not add dublicate in aur List  when  value of two nearby right pointers is same
 
                       right-=1
                elif sum <0:
                    #  when sum is negative then we  move left pointer because  array is sorted.
                    left+=1
                else:
                    right -=1
                    # when sum is possitive then we  move right pointer because  array is sorted.
        return  lst

                


       