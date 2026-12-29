# Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

CountEven = lambda No : (No % 2 == 0)  

def main():
    Data = []

    Size = int(input("Enter the Number of Elements : "))

    print("Enter the Element")

    for no in range(Size):
        no = int(input())
        Data.append(no)

    FData = list(filter(CountEven,Data))

    print("Count of Even Numbers is :",len(FData))    

if __name__=="__main__":
    main()