def AreaCircle(Radius, PI = 3.14):
    Area = 0
    Area = Radius * Radius * PI
    return Area
def main():
    Radius = float(input("Enter the Radius :"))

    Result = AreaCircle(Radius,PI= 3.14)

    print("Area of Circle is :",Result)

if __name__=="__main__":
    main()    