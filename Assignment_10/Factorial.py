def Factorial(No):
    Fact = 1
    for i in range(1, No + 1):
        Fact = Fact * i
    return Fact
def main():
    No = int(input("Enter the Number:"))

    Result = Factorial(No)

    print("Fcatorail is :",Result)

if __name__=="__main__":
    main()    