from functools import reduce

Product = lambda A,B: A*B

def main():
    Data = []

    Size = int(input("Enter the number of Element: "))

    print("Enter the Elements :")

    for no in range(Size):
        no = int(input())
        Data.append(no)

    RData = reduce(Product,Data)

    print("Product of all Elements :",RData)

if __name__=="__main__":
    main()