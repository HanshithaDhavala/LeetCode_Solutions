from collections import deque
class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q = deque(range(len(tickets))) # it stores the indeices of the queue
        time = 0
        while q:
            i = q.popleft()
            tickets[i] -= 1
            time += 1
            if i == k and tickets[i] == 0:
                return time
            if tickets[i] > 0:
                q.append(i)
        return time