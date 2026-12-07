import sys
inputI = -1
inputArr = []
spliter = "\n"
try:
    open("__localsystemflag__").close()
    f = open('inp.txt')
    env = 'local'
except FileNotFoundError:
    rawInput = sys.stdin.read()
    inputArr = rawInput.splitlines()
    
    inputI = 0
    f = None
    env = 'server'

def inputmethod():
    global inputI
    if f:
        return f.readline().strip()
    else:
        inputI+=1
        return inputArr[inputI-1]
        return input()



t = int(input())
for _ in range(t):
    n = int(input())
    xyArr = []
    for _ in range(n):
        xy = [*map(int,input().split())]
        xyArr.append(xy)

    xyArr.sort()

    ys = []
    for x,y in xyArr:
        ys.append(y)

    sortedYs = ys[:]
    sortedYs.sort()

    l = 0
    r = n-1
    while(l<n and sortedYs[l]==ys[l]):
        l+=1
    while(r>=0 and sortedYs[r]==ys[r]):
        r-=1

    # fill all in the left most with 'B' and rightmost with 'A'

    if r<=l:
        print('YES')
        continue
    oldN = n
    ys = ys[l:r+1]
    sortedYs = sortedYs[l:r+1]
    newN = len(ys)

    # A |__
    #
    # B  __
    #      |


    inf=float('inf')
    ARange = [-inf,inf]
    BRange = [-inf,inf]

    # start with A
    BRange[1] = ys[0]
    ARange[0] = ys[0]
    works = False
    for i in range(1,newN):
        if ARange[0]<ys[i]<ARange[1]:
            ARange[0] = ys[i]
        elif BRange[0]<ys[i]<BRange[1]:
            BRange[0] = ys[i]
        else:
            works = False
            break

    if works:
        print("YES")
        continue



    # Try with B
    inf=float('inf')
    ARange = [-inf,inf]
    BRange = [-inf,inf]

    BRange[0] = ys[0]

    fill = ['']*newN
    fill[0] = 'B'
    works = True
    for i in range(1,newN):
        if ys[i]<ys[0]:
            if ARange[0]<ys[i]<ARange[1]:
                ARange[0] = max(ARange[0],ys[i])
                BRange[1] = min(BRange[1],ys[i])
                fill[i] = 'A'
            else:
                works = False
                break
        else:
            if (BRange[0]<ys[i]<BRange[1]) and ARange[0]<ys[i]<ARange[1]:
                continue
            elif ARange[0]<ys[i]<ARange[1]:
                fill[i] = 'A'
                ARange[0] = max(ARange[0],ys[i])
                BRange[1] = min(BRange[1],ys[i])
            elif BRange[0]<ys[i]<BRange[1]:
                fill[i] = 'B'
                BRange[0] = max(BRange[0],ys[i])
            else:
                works = False
                break

    ARange = [-inf,inf]
    BRange = [-inf,inf]
    for i in reversed(range(0,newN)):
        if fill[i] == 'A':
            if not(ARange[0]<ys[i]<ARange[1]):
                works = False
                break
            ARange[1] = min(ARange[1],ys[i])
        elif fill[i] == 'B':
            if not(BRange[0]<ys[i]<BRange[1]):
                works = False
                break
            BRange[1] = min(BRange[1],ys[i])
            ARange[0] = max(ARange[0],ys[i])
        else:
            if ARange[0]<ys[i]<ARange[1] and BRange[0]<ys[i]<BRange[1]:
                continue
            elif ARange[0]<ys[i]<ARange[1]:
                