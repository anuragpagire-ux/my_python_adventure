def sumqube(n):
    sum=0
    for i in range (1,n+1):
        sum=sum+i**3
    return sum



print(sumqube(500000))

