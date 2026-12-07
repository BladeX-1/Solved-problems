import sys
inputI_23235231253 = -1
inputArr_6273468273 = []
try:
    open("__localsystemflag__").close()
    file_input_txt_2342349 = open('inp.txt')
    env = 'local'
except FileNotFoundError:
    rawInput_568279834 = sys.stdin.read()
    inputArr_6273468273 = rawInput_568279834.splitlines()
    
    inputI_23235231253 = 0
    file_input_txt_2342349 = None
    env = 'server'

def inputmethod():
    global inputI_23235231253
    if file_input_txt_2342349:
        return file_input_txt_2342349.readline().strip()
    else:
        inputI_23235231253+=1
        return inputArr_6273468273[inputI_23235231253-1]
        return input()



n,m,k = [*map(int,inputmethod().split())]
adj = [set() for _ in range(n)]
for _ in range(m):
    a,b = [*map(int,inputmethod().split())]
    a-=1
    b-=1
    adj[a].add(b)

from collections import deque
def graph_bfs(adj):
    # def graph_bfs(grid,y,x):
    addedToQue = set()
    n = len(adj)
    q = deque([0])
    addedToQue.add(0)
    parent = [-1]*n
    while q:
        top = q.popleft()
        if top==n-1:
            break
        for near in adj[top]:
            if near in addedToQue:
                continue
            addedToQue.add(near)
            q.append(near)
            parent[near] = top

    if parent[-1]==-1:
        return None
    return parent

def decompile(parent):
    n = len(parent)
    p = n-1
    seq = []
    while(p!=-1):
        seq.append(p)
        p = parent[p]

    seq.reverse()
    return len(seq)-1,seq

def removeEdges(adj,seq):
    for i in range(len(seq)-1):
        a,b = seq[i],seq[i+1]
        adj[a].remove(b)

answer = []
for _k in range(k):
    parent = graph_bfs(adj)
    if parent == None:
        answers = None
        break
    cost,seq = decompile(parent)
    answer.append([cost,seq])
    removeEdges(adj,seq)

if not answer:
    print(-1)
else:
    arr = []
    totalCost = sum(map(lambda e:e[0],answer))
    arr.append(str(totalCost))
    for cost,seq in answer:
        arr.append(str(cost+1))
        arr.append(' '.join(map(str,map(lambda x:x+1,seq))))
    s = '\n'.join(arr)
    print(s)