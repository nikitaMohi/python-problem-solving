def Prime(No):
    for i in range(2, No):
        if No% 2== 0:
            return False
    return True
def main():
    No = int(input("Enter the Number"))

    Result = Prime(No)

    if(Result == True):
        print("Number is prime")
    else:
        print("Number is not prime")  

if __name__=="__main__":
    main()               