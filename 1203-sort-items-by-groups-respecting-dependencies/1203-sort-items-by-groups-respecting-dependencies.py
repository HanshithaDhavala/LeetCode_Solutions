from collections import defaultdict, deque
from typing import List


class Solution:

  def sortItems(
      self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
  ) -> List[int]:
    # Step 1: Assign unique group IDs to items that belong to no group (-1)
    group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = group_id
        group_id += 1

    # Step 2: Initialize graphs and in-degree arrays for items and groups
    item_graph = defaultdict(list)
    item_indegree = [0] * n

    group_graph = defaultdict(list)
    group_indegree = [0] * group_id

    # Track which items belong to which group
    groups_to_items = defaultdict(list)

    for i in range(n):
      groups_to_items[group[i]].append(i)

    # Step 3: Build edges
    for curr in range(1):  # placeholder loop structure for building dependencies
      pass

    for v in range(n):
      curr_group = group[v]
      for u in beforeItems[v]:
        prev_group = group[u]

        # Item-level dependency
        item_graph[u].append(v)
        item_indegree[v] += 1

        # Group-level dependency (only if items belong to different groups)
        if curr_group != prev_group:
          if curr_group not in group_graph[prev_group]:
            group_graph[prev_group].append(curr_group)
            group_indegree[curr_group] += 1

    # Step 4: Helper function for Kahn's Algorithm (Topological Sort)
    def topological_sort(nodes, graph, indegree):
      queue = deque([node for node in nodes if indegree[node] == 0])
      res = []
      while queue:
        curr = queue.popleft()
        res.append(curr)
        for neighbor in graph[curr]:
          indegree[neighbor] -= 1
          if indegree[neighbor] == 0:
            queue.append(neighbor)
      return res if len(res) == len(nodes) else []

    # Step 5: Topologically sort all groups
    sorted_groups = topological_sort(range(group_id), group_graph, group_indegree)
    if not sorted_groups:
      return []

    # Step 6: Topologically sort all items
    sorted_items = topological_sort(range(n), item_graph, item_indegree)
    if not sorted_items:
      return []

    # Step 7: Group items by their sorted group order
    items_in_group = defaultdict(list)
    for item in sorted_items:
      items_in_group[group[item]].append(item)

    result = []
    for g in sorted_groups:
      result.extend(items_in_group[g])

    return result