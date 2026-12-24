def Square(No):
    Result = No * No
    return Result

def main():
    No = int(input("Enter the Number"))
   
    Result = Square(No)

    print(Result)
 
if __name__=="__main__":
    main()       