# Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

string = lambda s :len(s) > 5 

def main():
    Data = []

    Size = int(input("Enter the Number of  string : "))

    print("Enter the string")

    for _ in range(Size):
        word = input()
        Data.append(word)

    FData  = list(filter(string,Data))

    print("List of strings having greater than 5",FData)    

if __name__=="__main__":
    main()
