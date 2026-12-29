# Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

Divisible = lambda No : (No % 5 == 0 and No % 3 == 0)

def main():
    Data = []

    Size = int(input("Enter the Number of Elements : "))

    print("Enter the Element")

    for no in range(Size):
        no = int(input())
        Data.append(no)

    FData = list(filter(Divisible,Data))

    print("Number is Divisible By 3 and 5",FData)
        
if __name__=="__main__":
    main()