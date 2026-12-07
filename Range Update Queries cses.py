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



n,q = [*map(int,inputmethod().split())]
arr = [*map(int,inputmethod().split())]
assert len(arr)==n, "Length of input array must be equal to n"
segTree = [0]*(4*n)

def buildTree(i,arrL,arrR):
    if arrR<arrL:
        return
    elif arrR==arrL:
        segTree[i] = arr[arrL]
        return
    
    arrM = (arrL+arrR)//2
    buildTree(2*i+1,arrL,arrM)
    buildTree(2*i+2,arrM+1,arrR)

def increaseByU(i,arrL,arrR,segL,segR,u):
    # no overlap
    if segR<arrL or arrR<segL:
        return
    # no range
    elif segR<segL:
        return
    # full overlap
    elif arrL<=segL and segR<=arrR:
        segTree[i]+=u
        return

    # not-leaf  AND  have pending updates on current node
    # so, pass the updates to its direct children
    # if segL<segR and segTree[i]>0:
    #     segTree[2*i+1] += segTree[i]
    #     segTree[2*i+2] += segTree[i]
    #     segTree[i] = 0

    segM = (segL+segR)//2
    increaseByU(2*i+1,arrL,arrR,segL,segM,u)
    increaseByU(2*i+2,arrL,arrR,segM+1,segR,u)

def queryK(i,segL,segR,k):
    if k<segL or segR<k:
        return 0
    if segL==segR==k:
        return segTree[i]
    if segTree[i]:
        segTree[2*i+1] += segTree[i]
        segTree[2*i+2] += segTree[i]
        segTree[i] = 0
    segM = (segL+segR)//2
    left = queryK(2*i+1,segL,segM,k)
    right = queryK(2*i+2,segM+1,segR,k)
    return left+right

buildTree(0,0,n-1)
answers = []
for _ in range(q):
    code, *rest = [*map(int,inputmethod().split())]
    if code==1:
        a,b,u = rest
        a-=1
        b-=1
        increaseByU(0,a,b,0,n-1,u)
    elif code==2:
        k = rest[0]
        k-=1
        ans = queryK(0,0,n-1,k)
        answers.append(str(ans))

print('\n'.join(answers))