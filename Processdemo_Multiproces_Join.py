import time
import multiprocessing

def sumeven(No):
    print("Sumeven thread started.")
    sum=0
    for i in range(2,No,2):
        sum = sum + i
    print("some of even :",sum)  
    

def sumeodd(No):

    print("Sumeodd thread started.")
    sum=0
    for i in range(1,No,2):
        sum = sum + i
    print("some of odd :",sum)  
    

def main():
    print("Main Thread  Started. ")
    start_time = time.perf_counter()

    t1=multiprocessing.Process(target=sumeven,args=(90000000,))
    t2=multiprocessing.Process(target=sumeodd,args=(90000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()
    
    end_time = time.perf_counter()

    print(f"Time Required :{end_time-start_time:.4f}")
    
    print("Main Thread Terminated ")


if __name__ == "__main__":
    main()
    