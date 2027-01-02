import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        mp = defaultdict(list)

        for x, y in points:
            d = x**2 + y**2
            distances.append(d)
            mp[d].append([x, y])

        heapq.heapify(distances)
        ans = []
        while k:
            ans.append(mp[heapq.heappop(distances)].pop())
            k -= 1
        return ans