# parallel processing
import threading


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

    t1 = threading.Thread(target=add,args=(11,10,))
    t2 = threading.Thread(target=sub,args=(11,10,))
    
 

    print("Mainthread TERMINATED.")



if __name__ =="__main__":
    main()