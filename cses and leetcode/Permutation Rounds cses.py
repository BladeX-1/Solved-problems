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



n = int(inputmethod())
arr = [*map(lambda x:x-1,map(int,inputmethod().split()))]

cycles = []
seen = [False]*n
for i in range(n):
    if seen[i]:
        continue
    temp = []
    first = i
    p = arr[i]
    while(p!=first):
        seen[p] = True
        temp.append(p)
        p = arr[p]
    temp.append(p)
    seen[p] = True

    cycles.append(temp)

import math
import functools
M = 10**9+7
def lcm(a,b):
    return (a*b//math.gcd(a,b))%M

ans = math.lcm(*map(len,cycles))
# ans = functools.reduce(lcm,map(len,cycles))
print(ans%M)