def ChkGreater(a,b):
    if a > b:
        print("greater Number is",a)
    elif b > a:
        print("greater Number is",b)
    else:
        print("Both Number are equal")

def main():
    a = int(input("Enter first Number"))
    b = int(input("Enter second Number"))

    ChkGreater(a,b)

if __name__ =="__main__":
    main()