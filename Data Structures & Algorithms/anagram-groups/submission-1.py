class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for x in strs:
            count = [0]*26
            for j in x:
                idx = ord(j) - ord('a')
                count[idx] += 1
            key = tuple(count)
            anagrams[key].append(x)
        return list(anagrams.values())



