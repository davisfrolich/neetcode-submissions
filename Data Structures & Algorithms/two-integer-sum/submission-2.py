class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = defaultdict(int)
        for i, x in enumerate(nums):
            residual = target - x
            if residual in seen:
                return [seen[residual], i]
            seen[x] = i



        