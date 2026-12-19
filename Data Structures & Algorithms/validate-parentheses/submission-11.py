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
        # for i in s:
        #     if i not in map_list:
        #         stack.append(i)
        #     else:
        #         if stack and stack.pop() != map_list[i]:
        #             return False
        # return True if len(stack) == 0 else False

