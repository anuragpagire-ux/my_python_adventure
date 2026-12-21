def addition(no1,no2):
    result= None
    result=no1+no2
    return result


def main():
    ans=addition(10,11)
    print(ans)
    ans=addition(10.5,11.11)
    print(ans)
    ans=addition("jayesh","rakesh")
    print(ans)
 
if __name__=="__main__":
    main()