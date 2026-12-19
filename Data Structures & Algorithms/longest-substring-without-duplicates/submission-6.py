class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        slen = len(s)
        max_l = 0
        arr = set()
        while r < slen:
            if s[r] not in arr:
                arr.add(s[r])
                max_l = max(max_l, r-l+1)
                r += 1
            else:
                arr.remove(s[l])
                l += 1
        return max_l;