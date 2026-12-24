def Cube(No):
    Result = No ** 3
    return Result

def main():
    No = int(input("Enter the Number :"))

    Result = Cube(No)

    print(Result)

if __name__=="__main__":
    main()    