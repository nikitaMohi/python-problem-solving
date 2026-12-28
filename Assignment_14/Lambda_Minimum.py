Min = lambda No1,No2 : No1 if No1 < No2 else No2

def main():
    No1 = int(input("Enter the First Number :"))
    No2 = int(input("Enter the Second Number :"))

    print("Minimum Number is :",Min(No1,No2))

if __name__ == "__main__":
    main()
