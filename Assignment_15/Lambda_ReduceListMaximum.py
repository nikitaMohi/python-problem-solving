# Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.

from functools import reduce

Max = lambda A,B : A if A > B else B

def main():
    Data = []

    Size = int(input("Enter the Number of Elements :"))

    for no in range(Size):
        no = int(input())
        Data.append(no)

    RData = reduce(Max,Data)

    print("Maximum Number is :",RData)


if __name__=="__main__":
    main()