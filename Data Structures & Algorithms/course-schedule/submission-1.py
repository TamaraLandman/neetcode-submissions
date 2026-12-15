class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        visited = set()
        adj = {course: [] for course in range(numCourses)}
        for crs, pre in prerequisites:
            adj[crs].append(pre)

        def dfs(course):
            # cycle detected
            if course in visited: return False

            # no more pre-reqs: it's safe
            if adj[course] == []: return True

            visited.add(course)
            # otherwise, continue recursing into the prereqs
            for pre_req in adj[course]:
                if not dfs(pre_req): return False
            adj[course] = []
            visited.remove(course)
            return True


        for course in range(numCourses):
            if not dfs(course):
                return False
        return True


