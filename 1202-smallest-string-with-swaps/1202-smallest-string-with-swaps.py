class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))

        def find(i):
            if parent[i] == i:
                return i
            parent[i] = find(parent[i])
            return parent[i]

        def union(i, j):
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j

        # Build connected components using Union-Find
        for u, v in pairs:
            union(u, v)

        # Group indices by their root parent
        from collections import defaultdict
        components = defaultdict(list)
        for i in range(len(s)):
            components[find(i)].append(i)

        res = list(s)
        # For each component, sort indices and characters, then map them back
        for indices in components.values():
            chars = sorted([s[i] for i in indices])
            indices.sort()
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return "".join(res)