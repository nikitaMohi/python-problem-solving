Largest = lambda No1,No2, No3: No1 if (No1 > No2 and No1 > No3) else (No2 if No2 > No3 else No3)
    
def main():
    No1 = int(input("Enter the First Number :"))
    No2 = int(input("Enter the second Number :"))
    No3 = int(input("Enter the Third Number :"))

    print("Largest Number is :",Largest(No1,No2,No3)) 

if __name__=="__main__":
    main()