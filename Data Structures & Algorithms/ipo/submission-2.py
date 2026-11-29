import heapq
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        projects = list(sorted(zip(capital, profits), key = lambda x: (x[0], x[1])))
        i, projectHeap = 0, []

        for _ in range(k):
            while i < len(projects) and projects[i][0] <= w:
                heapq.heappush_max(projectHeap, projects[i][1])
                i += 1
            if projectHeap:
                w += heapq.heappop_max(projectHeap)
                k -= 1

        return w
            


