class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []
        path = []
        def backtrack():
            if len(path) == len(nums):
                res.append(path[:])
                return
            for num in nums:
                if num not in path:
                    path.append(num)
                    backtrack()
                    path.pop()
        backtrack()
        return res