def Binary(No):
    Result = ""
    while No > 0:
        Digit = No % 2
        Result = str(Digit) + Result
        No = No // 2
    return Result    
def main():
    No = int(input("Enter the Number:"))

    Ans = Binary(No)

    print(Ans)
if __name__=="__main__":
    main()