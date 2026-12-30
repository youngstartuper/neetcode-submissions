class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        first = {}
        second = {}

        for i in s:
            first[i] = first.get(i, 0) + 1

        for b in t:
            second[b] = second.get(b, 0) + 1

        return first == second