import sys
from collections import deque
input = sys.stdin.readline

n, m, v = map(int , input().split())

graph_dfs = [[0] * (n+1) for _ in range(n+1)]
graph_bfs = [[] for _ in range(n+1)]
visited = [False] * (n+1)

for i in range(m) :
  x , y = map(int, input().split())
  graph_dfs[x][y] = 1
  graph_dfs[y][x] = 1
  graph_bfs[x].append(y)
  graph_bfs[y].append(x)

for i in range(1, n+1):
    graph_bfs[i].sort()
res = []

def dfs(a) :
  if visited[a] :
    return
  res.append(a)
  visited[a] = True

  for i in range(1,n+1) :
    if graph_dfs[a][i] == 1 :
      dfs(i)
dfs(v)

dq = deque()
dq.append(v)
visited = [False] * (n+1)
res_bfs = [v]
visited[v] = True
while dq :
  cur = dq.popleft()
  for i in graph_bfs[cur] :
    if not visited[i] :
      dq.append(i)
      res_bfs.append(i)
      visited[i] = 1

print(*res)
print(*res_bfs)