def Sumession(values):
    sum = 0
    for i in values:
        sum=sum+i
    print("Sumession is:",sum)           



def main():
    data= list()
    size = int(input("Enter a number of element:"))
    print("Please inter a elements:")

    for i in range(size):
        no = int(input())
        data.append(no)
    
    Sumession(data)
    
    
    
if __name__=="__main__":
    main()
