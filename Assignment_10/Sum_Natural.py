def Sum(No):
    Sum = 0
    for i in range(1,No + 1):
        Sum = Sum + i
    return Sum

def main():
    No = int(input("Enter the Number"))

    Result = Sum(No)

    print(Result)

if __name__=="__main__":
    main()    