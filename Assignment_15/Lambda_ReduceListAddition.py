# Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

Addition = lambda A,B: A+B

def main():
    Data = []

    Size = int(input("Enter the number of Element: "))

    print("Enter the Elements :")

    for no in range(Size):
        no = int(input())
        Data.append(no)

    RData = reduce(Addition,Data)

    print("Addition of all Elements :",RData)

if __name__=="__main__":
    main()