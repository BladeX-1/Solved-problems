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


primes = [2]
count = 0
for new in range(3,int(10**(4.5))+2):
    sqrtNew = int(new**0.5)
    isPrime = True
    for p in primes:
        count+=1
        if p>sqrtNew:
            break
        if new%p==0:
            isPrime = False
    if isPrime:
        primes.append(new)
import math
import itertools
from collections import Counter

def getGreatestDivisor(factors,k):
    # print(factors)
    keys = list(factors.keys())
    def inner(i,accum,answers):
        if i==len(keys):
            answers.append(accum)
            return
        for j in reversed(range(factors[keys[i]]+1)):
            if accum*keys[i]**j<=k:
                inner(i+1,accum*keys[i]**j,answers)
    divisors = []
    inner(0,1,divisors)
    # print(divisors)
    return max(divisors)

t = int(inputmethod())
for _ in range(t):
    n,k = [*map(int,inputmethod().split())]
    if k>=n:
        print(1)
        continue
    elif k==1:
        print(n)
        continue

    factors = Counter()
    nTemp = n
    for p in primes:
        if p>math.sqrt(nTemp):
            break
        while(nTemp%p==0):
            factors[p]+=1
            nTemp//=p
    if nTemp!=1:
        factors[nTemp]+=1
    greatestDivisor = getGreatestDivisor(factors,k)
    print(n//greatestDivisor)