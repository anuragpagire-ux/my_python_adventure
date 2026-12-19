def Addition(no1,no2):
    result=0
    result=no1+no2
    return result

def Subtraction(no1,no2):
    result=0
    result=no1-no2
    return result

def main():
    value1=int(input("enter first number:"))
    value2=int(input("enter second number:"))

    ans= Addition(value1,value2)
    print("Addition is :",ans)

    ans= Subtraction(value1,value2)
    print("subtraction is :",ans)
    
if __name__=="__main__":
    main()
    