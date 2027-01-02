# parallel processing
import threading as td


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

    t1 = td.Thread(target=add,args=(11,10,))
    t2 = td.Thread(target=sub,args=(11,10,))
    t1.start()
    t2.start()
 

    print("Mainthread TERMINATED.")



if __name__ =="__main__":
    main()