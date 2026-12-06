class Solution:
    def isValid(self, s: str) -> bool:
        map_list = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        stack = []

        for i in s:
            if i not in map_list:
                stack.append(i)
            else:
                if not stack or stack.pop() != map_list[i]:
                    return False
        return not stack