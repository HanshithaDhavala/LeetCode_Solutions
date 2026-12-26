from collections import deque


class RecentCounter:

    def __init__(self):
        self.requests = deque()

    def ping(self, t: int) -> int:
        self.requests.append(t)
        window_start = t - 3000
        while self.requests and self.requests[0] < window_start:
            self.requests.popleft()
        return len(self.requests)