
from MarvellousTools import *


addition= lambda a,b:a+b

increment= lambda No:No+1

CheckEven= lambda No:(No%2==0)

def main():
    data=[1,2,3,4,5,6,7,8,9,10]
    print("input:",data)   #[1, 2, 3, 4, 5, 6, 7, 8]


    fdata=list(filter(CheckEven,data))
    print("Filterd data:",fdata) #[2, 4, 6, 8]

    Mdata=list(map(increment,fdata))
    print("Maped data",Mdata)  # [3, 5, 7, 9]

    Rdata= ReduceX(addition,data)
    print("Reduced Data :",Rdata)    #Reduced Data : 55



if __name__=="__main__":
    main()