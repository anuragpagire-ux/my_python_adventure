def addition(a,b):
    return (a+b)

def increment(No):
    return No+1


def CheckEven(No):
    return (No%2==0)


def MapX(task,elements):
    result=[]
    for no in elements:
        ret=task(no)
        ret.append(ret)
        
    return result

def ReduceX(task,element):
    ret=0
    for no in element:
        ret=task(ret,no)
    return ret    


    

def filterX(task,element):
    result=[]
    for no in element:
        ret=task(no)

        if ret==True:
            result.append(no)

    return result

def main():
    data=[1,2,3,4,5,6,7,8,9,10]
    print("input:",data)   #[1, 2, 3, 4, 5, 6, 7, 8]


    fdata=list(filter(CheckEven,data))
    print("Filterd data:",fdata) #[2, 4, 6, 8]

    Mdata=list(map(increment,fdata))
    print("Maped data",Mdata)  # [3, 5, 7, 9]

    Rdata= ReduceX(addition,data)
    print("Reduced Data",Rdata)    #



if __name__=="__main__":
    main()