class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # if numbers[0]+numbers[len(numbers)-1] < target:
        #     return []
        l, r = 0, len(numbers)-1
        while l < r:
            if numbers[l]+numbers[r] == target:
                return [l+1, r+1]
            elif numbers[l]+numbers[r] > target:
                r -= 1
            else:
                l += 1
        return []