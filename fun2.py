def factorial(n):
    result=1
    for i in range(1,n+1):#1 to 7
        result=result*i
    return result

N=int(input("Enter N: "))#7
print(factorial(N))

"""
n=6
n!=6!=1x2x3x4x5x6
"""