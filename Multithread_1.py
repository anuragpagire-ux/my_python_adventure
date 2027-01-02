def add(a,b):
    ans=0
    ans=a+b
    print("Addition is :",ans)

def sub(a,b):
    ans=0
    ans=a-b
    print("Subtraction is :",ans)

def main():
    print("Mainthread START.")



    print("addition is :",add(11,10))
    
    print("addition is :",sub(11,10))

    print("Mainthread TERMINATED.")



if __name__ =="__main__":
    main()