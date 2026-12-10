class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}
        i = 0
        while i < len(nums):
            pos[nums[i]] = i
            i += 1

        j = 0
        while j < len(operations):
            old_val = operations[j][0]
            new_val = operations[j][1]
            idx = pos[old_val]
            nums[idx] = new_val
            del pos[old_val]
            pos[new_val] = idx
            j += 1

        return nums