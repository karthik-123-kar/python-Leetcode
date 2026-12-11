class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        # for i in range(len(nums)):
        #     nums[i] = nums[i] * nums[i]
        # nums.sort()
        # return nums

        ans = []
        for x in nums:
            ans.append(x**2)
        ans.sort()
        return ans
            
            



















        