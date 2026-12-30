class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        def extra(idx : int) -> int:
            if idx == 0:
                return 0
            base = extra(idx // 2)
            return base if idx % 2 == 0 else 1 - base

        return extra(k-1)
        