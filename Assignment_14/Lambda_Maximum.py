Max = lambda No1,No2: No1 if No1 > No2  else No2


def main():
    No1 = int(input("Enter the first Number :"))
    No2 = int(input("Enter the second Number :"))

    print("Maximum Number is :",Max(No1,No2))

if __name__ == "__main__":
    main()