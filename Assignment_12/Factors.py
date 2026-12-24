def Factors(No):
    for i in range(1,No):
       if No % i == 0:
           print(i)

def main():
    No = int(input("Enter the Number"))

    Factors(No)

if __name__== "__main__":
    main()               
        