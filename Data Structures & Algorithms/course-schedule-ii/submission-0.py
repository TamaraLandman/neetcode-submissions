class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        adj = {i:[] for i in range(numCourses)}

        for crs, pre in prerequisites:
            adj[crs].append(pre)

        # if node in cycle, we have a cycle so return false
        cycle = set()
        # keeps track of everything added to the order list (fully processed)
        visit = set()
        order = []

        def dfs(crs):
            if crs in cycle:
                return False

            # has already been added to order so we can move on
            if crs in visit:
                return True
            
            cycle.add(crs)
            for pre in adj[crs]:
                if dfs(pre) == False:
                    return False
            cycle.remove(crs)
            visit.add(crs)
                
            order.append(crs)
            return True

        for c in range(numCourses):
            if dfs(c) == False:
                return []
        return order


        

