def Area (radius,pi=3.14):
    result=None
    result=pi*radius*radius
    return result

def main():
    ans=Area(10.5) #defoult arguments 
    print(ans)

    ans=Area(10.5,7.5)  #
    print(ans)

    ans=Area(pi=7.5,radius=10.5)    #
    print(ans)



if __name__=="__main__":
    main()