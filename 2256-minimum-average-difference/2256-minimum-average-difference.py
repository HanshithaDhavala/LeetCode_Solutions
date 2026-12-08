class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = 0
        for x in nums:
            total_sum += x

        left_sum = 0
        best_diff = 10**18
        best_idx = 0

        for i in range(n):
            left_sum += nums[i]
            left_avg = left_sum // (i + 1)

            rem_count = n - i - 1
            if rem_count > 0:
                right_sum = total_sum - left_sum
                right_avg = right_sum // rem_count
            else:
                right_avg = 0

            diff = left_avg - right_avg
            if diff < 0:
                diff = -diff

            if diff < best_diff:
                best_diff = diff
                best_idx = i
                if best_diff == 0:
                    return best_idx

        return best_idx