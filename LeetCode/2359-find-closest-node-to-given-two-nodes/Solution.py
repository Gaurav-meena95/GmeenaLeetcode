class Solution:
    def closestMeetingNode(self, edges: list[int], node1: int, node2: int) -> int:
        n = len(edges)
        def dfs(edges,node,dist,visted):
            visted[node] = True
            v = edges[node]
            if v != -1 and not visted[v] :
                visted[v] = True
                dist[v] = 1 + dist[node]
                dfs(edges,v,dist,visted)

        dist_1 = [float('inf')]*n
        dist_2 = [float('inf')]*n

        visted_1 = [False] * n
        visted_2 = [False] * n
        dist_1[node1] = 0
        dist_2[node2] = 0

        dfs(edges,node1,dist_1,visted_1)
        dfs(edges,node2,dist_2,visted_2)
        ans = -1
        minD_till_now = float('inf')
        for i in range(n):
            maxD = max(dist_1[i],dist_2[i])
            if minD_till_now > maxD:
                minD_till_now = maxD
                ans = i
        return ans