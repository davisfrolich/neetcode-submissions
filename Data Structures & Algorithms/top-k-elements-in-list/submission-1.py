class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, c in counts.items():
            buckets[c].append(num)
        result = []
        for c in range(len(buckets) - 1, 0, -1):
            for num in buckets[c]:
                result.append(num)
                if len(result) == k:
                    return result
        
    