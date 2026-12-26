import threading


def Hello():
    print("inside Hello:",threading.get_ident())

def demo():
    print("inside demo:",threading.get_ident())

def main():
    print("Inside main :",threading.get_ident())
    
    t1 = threading.Thread(target=demo)
    t2 = threading.Thread(target=Hello)
    
    t2.start()
    t1.start()

if __name__ == "__main__":
    main()
    