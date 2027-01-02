
import multiprocessing
import time

def sumqube(no):
    total = 0
    for i in range(1, no + 1):
        total = total + (i ** 3)
    return total


def main():
    start_time = time.perf_counter()

    Data = [1000000, 20000000, 30000000, 40000000, 50000000]

    with multiprocessing.Pool() as pobj:
        result = pobj.map(sumqube, Data)

    end_time = time.perf_counter()

    print("Results:", result)
    print(f"Time Required: {end_time - start_time:.4f} seconds")


if __name__ == "__main__":
    main()
