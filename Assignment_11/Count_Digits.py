def CountDigits(No):
    iCount = 0
    while No > 0:
        iCount = iCount + 1
        No = No // 10
    return iCount

def main():
    No = int(input("Enter the Number :"))

    Result = CountDigits(No)

    print(Result)

if __name__=="__main__":
    main()        