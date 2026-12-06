class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""
        for i in range(0, len(strs[0])):
            for word in strs:
                if i >= len(word) or strs[0][i] != word[i]:
                    return res
            res += strs[0][i]
        return res 