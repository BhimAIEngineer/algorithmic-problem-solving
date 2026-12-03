from collections import defaultdict, deque
from typing import List


class Solution:

    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_graph = defaultdict(list)
        item_indegree = [0] * n

        group_graph = defaultdict(list)
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                prev_group = group[prev]
                if prev_group != curr_group:
                    group_graph[prev_group].append(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(num_nodes: int, graph: dict, indegree: List[int]) -> List[int]:
            queue = deque(i for i in range(num_nodes) if indegree[i] == 0)
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        queue.append(nei)
            return order if len(order) == num_nodes else []

        ordered_items = topo_sort(n, item_graph, item_indegree)
        if not ordered_items:
            return []

        ordered_groups = topo_sort(total_groups, group_graph, group_indegree)
        if not ordered_groups:
            return []

        items_in_group = defaultdict(list)
        for item in ordered_items:
            items_in_group[group[item]].append(item)

        result = []
        for grp in ordered_groups:
            result.extend(items_in_group[grp])

        return result