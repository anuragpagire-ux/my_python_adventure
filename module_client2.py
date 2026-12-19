import arithematic as AR

def main():
    value1=int(input("enter first number:"))
    value2=int(input("enter second number:"))

    ans= AR.Addition(value1,value2)
    print("Addition is :",ans)

    ans= AR.Subtraction(value1,value2)
    print("subtraction is :",ans)
    
if __name__=="__main__":
    main()
    