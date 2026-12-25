def Sumession(values):
    sum = 0
    for i in values:
        sum=sum+i
    return sum          



def main():
    data= list()
    size = int(input("Enter a number of element:"))
    print("Please inter a elements:")

    for i in range(size):
        no = int(input())
        data.append(no)
    
    ans = Sumession(data)
    print("Sumession is :",ans)
    
    
if __name__=="__main__":
    main()
