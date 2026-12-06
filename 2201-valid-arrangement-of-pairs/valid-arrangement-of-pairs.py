


class Solution:

    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        in_degree = defaultdict(int)
        out_degree = defaultdict(int)

        # Build the directed graph and track degrees
        for u, v in pairs:
            graph[u].append(v)
            out_degree[u] += 1
            in_degree[v] += 1

        # Find the starting node (Eulerian path start has out_degree - in_degree == 1)
        start_node = pairs[0][0]
        for node in out_degree:
            if out_degree[node] - in_degree[node] == 1:
                start_node = node
                break

        # Iterative Hierholzer's Algorithm
        stack = [start_node]
        path = []

        while stack:
            curr = stack[-1]
            if graph[curr]:
                next_node = graph[curr].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        # Reverse the nodes to get the correct order and convert back to pairs
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
