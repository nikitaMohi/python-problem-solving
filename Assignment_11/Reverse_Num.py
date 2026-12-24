def Reverse(No):
    Rev = 0
    while No > 0:
       Digits = No % 10
       Rev = Rev * 10 + Digits
       No = No // 10
    return Rev   


def main():
    No = int(input("Enter the Number:"))

    Result = Reverse(No)

    print(Result)

if __name__=="__main__":
    main()