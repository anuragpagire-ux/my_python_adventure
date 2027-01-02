import time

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
    start_time = time.perf_counter()
    sumeven(900000000)
    sumeodd(900000000)
    end_time = time.perf_counter()
    print(f"Time Required :{end_time-start_time:.4f}")


if __name__ == "__main__":
    main()
    