n, m = map(int, input().split())
grid = []
for i in range(n):
    arr = list(map(int, input().split()))
    grid.append(arr)
def fn(heights):
    stack = []
    max_area = 0
    k = len(heights)
    for i in range(k+1):
        if i < k:
            curr = heights[i]
        else:
            curr = 0
        while stack and heights[stack[-1]] > curr:
            h = heights[stack.pop()]
            if stack:
                l = stack[-1]
            else:
                l = -1
            w = i - l -1 
            area = h * w
            max_area = max(max_area,area)
        stack.append(i)
    return max_area
                
    
    
    
heights = [0] * m
ans = 0

for i in range(n):
    for j in range(m):
        if grid[i][j] == 1:
            heights[j] += 1
        else:
            heights[j] = 0
    ans = max(ans, fn(heights))
print(ans)
            
            
            
        