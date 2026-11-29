import heapq
class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        projects = list(sorted(zip(capital, profits), key = lambda x: (x[0], x[1])))
        i, projectHeap = 0, []

        while k > 0 and i < len(projects):
            if projects[i][0] <= w:
                heapq.heappush_max(projectHeap, projects[i][1])
                i += 1
            elif projectHeap:
                w += heapq.heappop_max(projectHeap)
                k -= 1
            else:
                return w

        while k > 0 and projectHeap:
            w += heapq.heappop_max(projectHeap)
            k -= 1

        return w
            


