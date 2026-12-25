def sumession(values):
    print("values from sumession function:",values)


def main():
    data= list()
    size = int(input("Enter a number of element:"))
    print("Please inter a elements:")

    for i in range(size):
        no = int(input())
        data.append(no)
    
    sumession(data)

    
if __name__=="__main__":
    main()
