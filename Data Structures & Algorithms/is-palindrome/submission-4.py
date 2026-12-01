class Solution:
    def isPalindrome(self, s: str) -> bool:
        news = "".join(char for char in s if char.isalnum()).lower()
        lpointer = 0
        rpointer = len(news)-1
        while lpointer < rpointer:
            if news[lpointer] != news[rpointer]:
                return False
            lpointer += 1
            rpointer -= 1
        return True


