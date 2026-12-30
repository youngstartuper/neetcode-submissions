class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        out = []
        while len(out) < len(min(strs, key=len)):
            now = strs[0][:len(out) + 1]
            for i in strs:
                if i[:len(out) + 1] != now:
                    return ''.join(out)
            out.append(now[-1])
        return ''.join(out)