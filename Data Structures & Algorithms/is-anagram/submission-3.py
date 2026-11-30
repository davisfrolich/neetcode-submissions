class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count_s = defaultdict(int)
        count_t = defaultdict(int)
        for x, y in zip(s, t):
            count_s[x] += 1
            count_t[y] += 1
        return count_s == count_t
