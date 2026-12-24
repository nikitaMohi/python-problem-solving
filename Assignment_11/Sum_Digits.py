def SumDigits(No):
    iSum = 0
    while No > 0:
        Digit = No % 10
        iSum = iSum + Digit
        No = No // 10
        
    return iSum

def main():
    No = int(input("Enter the Number :"))

    Result = SumDigits(No)

    print(Result)

if __name__=="__main__":
    main()        