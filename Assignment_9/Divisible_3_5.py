def Divisible(No):
    return (No % 3 == 0) and (No % 5 == 0)
     

def main():
    No = int(input("Enter the Number"))

    Result = Divisible(No)

    if(Result == True):
        print("Divisible by 3 and 5")
    else:
        print("It Not Divisible by 3 and 5")

if __name__=="__main__":
    main()        
            