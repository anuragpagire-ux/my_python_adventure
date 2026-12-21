def Area (radius,pi):
    result=None
    result=pi*radius*radius
    return result

def main():
    ans=Area(10.5,3.14)
    print(ans)

    ans=Area(3.14,10.5)
    print(ans)
    
    ans=Area(pi=3.14,radius=10.5)
    print(ans)


if __name__=="__main__":
    main()