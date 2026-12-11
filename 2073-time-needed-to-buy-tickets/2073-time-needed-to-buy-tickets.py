class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        total = 0
        target = tickets[k]
        for i in range(len(tickets)):
            if i <= k:
                if tickets[i] < target:
                    total = total + tickets[i]
                else:
                    total = total + target
            else:
                if tickets[i] < target - 1:
                    total = total + tickets[i]
                else:
                    total = total + (target - 1)
        return total