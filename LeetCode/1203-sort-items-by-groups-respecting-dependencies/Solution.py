class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        def topo(graph,inDegree):
            count = len(graph)
            q = deque(i for i in range(count) if inDegree[i] == 0)
            order = []
            while q:
                curr = q.popleft()
                order.append(curr)
                for d in graph[curr]:
                    inDegree[d] -= 1
                    if inDegree[d] == 0:
                        q.append(d)
            return order if len(order) == count else []
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        for i in range(n):
            if group[i] == -1:
                group[i] = m

        itemgGraph = [[] for i in range(n)]
        groupGraph = [[] for j in range(m)]
        indegreItem = [0] * n
        indegreGraph = [0] * m
        for i in range(n):
            for v in beforeItems[i]:
                itemgGraph[v].append(i)
                indegreItem[i] += 1

                if group[i] != group[v]:
                    prevIteamGroup = group[v]
                    currIteamGroup = group[i]
                    groupGraph[prevIteamGroup].append(currIteamGroup)
                    indegreGraph[currIteamGroup] += 1
                    
        itemOrder = topo(itemgGraph,indegreItem)
        grouporder = topo(groupGraph,indegreGraph)

        if not itemOrder or not  grouporder:
            return []
        groupedItems = [[] for i in range(m)]
        for i in itemOrder:
            groupedItems[group[i]].append(i)
        ans = []
        for g in grouporder:
            ans.extend(groupedItems[g])
        return ans