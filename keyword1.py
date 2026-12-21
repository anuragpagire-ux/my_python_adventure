#positional arguments 
def display(name,marks,age):
    print("student name:",name)
    print("student marks:",marks)
    print("student age:",age)

def main():
    display(age=34,name="rahul",marks=78.90)
    # display(name="pooja",age=36,90.23)-->not allowed
    


if __name__=="__main__":
    main()
