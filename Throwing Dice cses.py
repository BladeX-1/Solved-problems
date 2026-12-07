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




import math

def fft(p):
    if len(p)==1:
        return p


    n = len(p)
    assert n%2==0, "Length of input must be a power of 2"

    evens = p[::2]
    odds = p[1::2]

    evenFFT = fft(evens)
    oddFFT = fft(odds)

    w = pow(math.e,2*math.pi*1j/n)

    ans = [0]*n
    for i in range(n//2):
        ans[i] = evenFFT[i]+pow(w,i)*oddFFT[i]
        ans[i+n//2] = evenFFT[i]-pow(w,i)*oddFFT[i]

    return ans

def ifft(p):
    def inside(p):
        if len(p)==1:
            return p

        n = len(p)
        assert n%2==0, "Length of input must be a power of 2"

        evens = p[::2]
        odds = p[1::2]

        evenFFT = inside(evens)
        oddFFT = inside(odds)

        w = pow(math.e,-2*math.pi*1j/n)

        ans = [0]*n
        for i in range(n//2):
            ans[i] = evenFFT[i]+pow(w,i)*oddFFT[i]
            ans[i+n//2] = evenFFT[i]-pow(w,i)*oddFFT[i]

        return ans

    ans = inside(p)
    return [*map(lambda x:x/len(p),ans)]

n = 32
import math
arr = [1,1,1,1,1,1]+[0]*(n-6)
# for i in range(n):
#     arr.append(math.cos(2*math.pi*i/n))

def cround(a,b):
    real = round(a.real,b)
    imag = round(a.imag,b)
    return real+1j*imag

def fftPowerAndInv(arr, p):
    fftArr = fft(arr)
    powerArr = [*map(lambda x:x**p,fftArr)]
    invArr = ifft(powerArr)
    return invArr


for p in range(6):
    invArr = fftPowerAndInv(arr, p)
    print(f"p={p}: ", [cround(x, 1).real for x in invArr])