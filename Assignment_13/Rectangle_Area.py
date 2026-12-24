def Area(length,width):
    return length * width
def main():
    length = float(input("Enter the length :"))
    width = float(input("Enter the width :"))

    Result = Area(length,width)

    print("Area of Reactangle is :",Result)

if __name__=="__main__":
    main()    