


class Solution:

  def minimumAverageDifference(self, nums: list[int]) -> int:
    n = len(nums)
    ans = 0
    min_diff = math.inf

    prefix_sum = 0
    total_sum = sum(nums)

    for i, num in enumerate(nums):
      prefix_sum += num
      suffix_sum = total_sum - prefix_sum

      # Calculate left average (integer division)
      left_avg = prefix_sum // (i + 1)

      # Calculate right average, handling the last index where right side is empty
      right_avg = 0 if i == n - 1 else suffix_sum // (n - 1 - i)

      diff = abs(left_avg - right_avg)

      # Strictly less than (<) ensures we keep the smallest index on ties
      if diff < min_diff:
        min_diff = diff
        ans = i

    return ans
