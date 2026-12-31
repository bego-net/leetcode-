from collections import defaultdict

class Solution:
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:

        hate = defaultdict(list)

        for u, v in dislikes:
            hate[u].append(v)
            hate[v].append(u)

        color = [-1] * (n + 1)

        def solve(u, color_u):

            for v in hate[u]:

                if color[v] == -1:
                    color[v] = 1 - color_u

                    if not solve(v, color[v]):
                        return False

                elif color[v] == color_u:
                    return False

            return True

        for node in range(1, n + 1):

            if color[node] == -1:
                color[node] = 0

                if not solve(node, color[node]):
                    return False

        return True