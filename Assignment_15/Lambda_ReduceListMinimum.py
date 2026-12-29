# Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element

from functools import reduce

Min = lambda A,B : A if A < B else B

def main():
    Data = []

    Size = int(input("Enter the Number of Elements :"))

    print("Enter the Element")

    for no in range(Size):
        no = int(input())
        Data.append(no)

    RData = reduce(Min,Data)

    print("Minimum Number is :",RData)    
         
if __name__=="__main__":
    main()