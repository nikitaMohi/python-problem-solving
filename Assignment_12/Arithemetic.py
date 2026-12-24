def Arithmetic(No1,No2):
    Ans = 0
    Ans = No1 + No2
    print("Addition is :",Ans)
    Ans = No2 - No1
    print("Subtraction is :",Ans)
    Ans = No1 * No2
    print("Multiplication is :",Ans)
    Ans = No1 / No2
    print("Division is :",Ans)

def main():
    No1 = int(input("Enter First Number:")) 
    No2 = int(input("Enter second Number:"))

    Arithmetic(No1,No2)

if __name__=="__main__":
    main()        


