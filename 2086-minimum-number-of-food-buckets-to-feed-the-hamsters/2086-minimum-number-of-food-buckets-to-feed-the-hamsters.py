class Solution:

  def minimumBuckets(self, hamsters: str) -> int:
    n = len(hamsters)
    h_list = list(hamsters)
    buckets = 0

    for i in range(n):
      if h_list[i] == 'H':
        # Check if already fed by a bucket on the left
        if i > 0 and h_list[i - 1] == 'B':
          continue

        # Prefer placing a bucket on the right to help future hamsters
        if i + 1 < n and h_list[i + 1] == '.':
          h_list[i + 1] = 'B'
          buckets += 1
        # Otherwise, place a bucket on the left
        elif i > 0 and h_list[i - 1] == '.':
          h_list[i - 1] = 'B'
          buckets += 1
        else:
          return -1

    return buckets