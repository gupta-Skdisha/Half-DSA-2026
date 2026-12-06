

class Solution:

    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # Assign unique group IDs to ungrouped items (-1)
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # Build dependency graphs for both items and groups
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id

        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                # Add a group edge only when items belong to different groups
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper function for Kahn's Topological Sort
        def topo_sort(graph, indegree, nodes):
            queue = deque([node for node in nodes if indegree[node] == 0])
            order = []
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in graph[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == len(nodes) else []

        # 1. Sort all groups and all items independently
        item_order = topo_sort(item_graph, item_indegree, range(n))
        group_order = topo_sort(group_graph, group_indegree, range(group_id))

        # Return empty if a cycle exists in either graph
        if not item_order or not group_order:
            return []

        # 2. Group the sorted items together while preserving their relative item order
        items_by_group = defaultdict(list)
        for item in item_order:
            items_by_group[group[item]].append(item)

        # 3. Combine groups in their valid topological order
        result = []
        for grp in group_order:
            result.extend(items_by_group[grp])

        return result
