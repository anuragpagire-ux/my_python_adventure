import MarvellousList as ml

def main():
    data= list()
    size = int(input("Enter a number of element:"))
    print("Please inter a elements:")

    for i in range(size):
        no = int(input())
        data.append(no)
    
    ans = ml.Sumession(data)
    print("Sumession is :",ans)
    
    
if __name__=="__main__":
    main()
