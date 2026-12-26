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



def filterX(task,element):
    result=[]
    for no in element:
        ret=task(no)

        if ret==True:
            result.append(no)

    return result

def main():
    data=[1,2,3,4,5,6,7,8]
    print("input:",data)


    fdata=list(filter(CheckEven,data))
    print("Filterd data:",fdata)

    Mdata=list(map(increment,fdata))
    print("Maped data",Mdata)


    



if __name__=="__main__":
    main()