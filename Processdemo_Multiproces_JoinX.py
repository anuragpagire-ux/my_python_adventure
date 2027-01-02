
import multiprocessing
import os

def sumeven():
    print("Sumeeven thread started with pid ....",os.getpid())
    print("PID parent process of someeven process :",os.getppid())
    

def sumeodd():

    print("Sumeodd thread started with pid ...",os.getpid())
    print("PID parent process of sumodd process :",os.getppid())
    

def main():
    print("Main process Started... ")

    print("main process PID is :",os.getpid())
    print("PID parent process of main process :",os.getppid())
    

    t1=multiprocessing.Process(target=sumeven)
    t2=multiprocessing.Process(target=sumeodd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()
    
    print("Main process Terminated ")


if __name__ == "__main__":
    main()
    