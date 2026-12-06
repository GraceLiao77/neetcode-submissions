class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        max_len = 0
        list_cur = set()
        for r in range(len(s)):
            while s[r] in list_cur:
                list_cur.remove(s[l])
                l += 1
            list_cur.add(s[r])
            max_len = max(max_len, r-l+1)
        return max_len