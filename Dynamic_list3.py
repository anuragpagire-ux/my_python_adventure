 

def main():
    data= list()
    size = int(input("Enter a number of element:"))
    print("Please inter a elements:")

    for i in range(size):
        no = int(input())
        data.append(no)
    
    sum = 0
    for i in data:
        sum=sum+i
    print("Sumession is:",sum)           

    
if __name__=="__main__":
    main()
