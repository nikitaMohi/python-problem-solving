# 1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.

Squares = lambda Result : (Result **2)

def main():
    Data = []

    Size = int(input("Enter number of Elements:"))

    print("Pls Enter the Elements")

    for i in range(Size):
        Result = int(input())
        Data.append(Result)

    MData =list (map(Squares, Data))

    print("List of Squares :",MData)

     
if __name__=="__main__":
    main()