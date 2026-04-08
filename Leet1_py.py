from typing import List # this line useful to indicate types, ex: nums: List[int]

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        list_length = len(nums);
        target_list = []
        for i in range(list_length):
            for j in range(i+1,list_length):
                if nums[i] + nums[j] == target:
                   target_list.append(i)
                   target_list.append(j)
                   break
        return target_list


my_obj = Solution()
result = my_obj.twoSum([2,7,11,15],9)
print(result)
