def CheckEven(No):
    return (No%2==0)

def Increament(No):
    return No+1

def main():
    data=[1,2,3,4,5,6,7,8]
    print("input:",data)


    fdata=list(filter(CheckEven,data))
    print("Filterd data:",fdata)

    mdata=list(map(Increament,fdata))
    print("maped data:",mdata)



if __name__=="__main__":
    main()