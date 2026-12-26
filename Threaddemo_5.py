import threading


def sumeven(No):
    sum=0
    for i in range(2,No,2):
        sum = sum + i
    print("some of even :",sum)  
    

def sumeodd(No):
    sum=0
    for i in range(1,No,2):
        sum = sum + i
    print("some of odd :",sum)  
    

def main():
    sumeven(100000)
    sumeodd(100000)


if __name__ == "__main__":
    main()
    