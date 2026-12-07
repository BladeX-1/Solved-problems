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



t = int(inputmethod())
for _ in range(t):
    n,c = [*map(int,inputmethod().split())]
    perm = [*map(lambda x:x-1,map(int,inputmethod().split()))]
    permInv = [-1]*n
    for i in range(n):
        permInv[perm[i]] = i

    points = [*map(int,inputmethod().split())]

    points_i_arr = []
    for i in range(n):
        points_i_arr.append([points[i],i])

    points_i_arr.sort(reverse=True)

    score = 0
    for i in range(n):
        if perm[i]==i:
            score+=points[i]

    for point,j in points_i_arr:
        if perm[j]==j:
            continue
        if point<=c:
            break
        k = permInv[j]
        perm[j],perm[k] = perm[k],perm[j]
        permInv[j] = j
        permInv[perm[k]] = k
        assert perm[j]==j
        score+=points[j]-c
        if perm[k]==k:
            score+=points[k]

    permCycles = []
    seen = set()
    for i in range(n):
        if i in seen:
            continue
        p = i
        cycle = []
        p = perm[p]
        while(p!=i):
            seen.add(p)
            cycle.append(p)
            p = perm[p]
        seen.add(p)
        cycle.append(p)

        permCycles.append(cycle)

    # print(permCycles)

    for cycle in permCycles:
        if len(cycle)==1:
            continue
        temp = 0
        for cy in cycle:
            temp+=points[cy]

        if temp-c*(len(cycle)-1)>0:
            score+=temp-c*(len(cycle)-1)

    print(score)