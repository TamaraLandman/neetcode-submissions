class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        visited = set()
        # create an adjacency matrix
        adj = {i : [] for i in range(n)}
        for e1, e2 in edges:
            adj[e1].append(e2)
            adj[e2].append(e1)
        
        def dfs(node, parent):
            if node in visited:
                return False
            visited.add(node)
            
            for neigh in adj[node]:
                if neigh == parent: continue
                if not dfs(neigh, node): return False
            return True





        return dfs(0, -1) and len(visited) == n
        