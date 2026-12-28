Divisible = lambda No : (No % 5 == 0)

def main():
    No = int(input("Enter the Number :"))

    print(Divisible(No))
    
if __name__ =="__main__":
    main()