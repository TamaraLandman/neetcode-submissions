class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        visited = set()
        adjacency_map = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            adjacency_map[crs].append(pre)

        def dfs(course):
            if adjacency_map[course] == []:
                return True
            if course in visited:
                return False

            visited.add(course)
            for pre in adjacency_map[course]:
                if not dfs(pre):
                    return False
            visited.remove(course)
            adjacency_map[course] = []
            return True

        for course in range(numCourses):
            if not dfs(course): return False
        return True

        