class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        g = defaultdict(list)
        indeg = [0] * numCourses
        for a, b in prerequisites:
            g[b].append(a)
            indeg[a] += 1

        ans = []
        # add the index (a) for every edge that has no in-degree
        # these are all the courses with 0 pre-reqs
        q = deque(i for i, x in enumerate(indeg) if x==0)

        # BFS
        while q:
           i = q.popleft()
           ans.append(i)
           # Finds the nodes connected to i
           for j in g[i]:
            # decrease the in-degree by 1
            indeg[j] -= 1
            # if it's zero now, process them
            if indeg[j] == 0:
                q.append(j)

        return ans if len(ans) == numCourses else []





        