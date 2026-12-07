t = int(input())
adj = [[] for i in range(t + 1)]
for _ in range(t-1):
    u,v = map(int,input().split())
    adj[u].append(v)
    adj[v].append(u)
ans = [0]* (t + 1)

def dfs(node, parent):
    total = node
    for d in adj[node]:
        if d != parent:
            total += dfs(d,node)
    ans[node] = total
    return total
dfs(1,0)
print(" ".join(map(str,ans[1:])))