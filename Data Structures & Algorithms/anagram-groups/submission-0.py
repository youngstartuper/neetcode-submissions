class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        j = {}
        for i in strs:
            kluch = ''.join(sorted(i))
            j.setdefault(kluch, []).append(i)
        return list(j.values())