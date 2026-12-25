from functools import reduce

CheckEven = lambda No:(No%2==0)

Increament = lambda No: (No+1)

def addition(a,b):
    return a+b

def main():
    data=[1,2,3,4,5,6,7,8]
    print("input:",data)


    fdata=list(filter(CheckEven,data))
    print("Filterd data:",fdata)

    mdata=list(map(Increament,fdata))
    print("maped data:",mdata)

    rdata= reduce(addition,mdata)
    print("data after reduce:",rdata)



if __name__=="__main__":
    main()