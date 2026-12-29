#Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.

Even = lambda No :(No % 2 == 0)

def main():
    Data = []

    Size = int(input("Enter the number of Element: "))

    print("Enter the Elements :")

    for i in range(Size):
        Result = int(input())
        Data.append(Result)

    FData = list(filter(Even,Data))

    print("List of Even Numbers :",FData)

if __name__=="__main__":
    main()