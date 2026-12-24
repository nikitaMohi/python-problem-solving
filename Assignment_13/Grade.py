def Grade(Marks):
    if Marks >= 75:
        print("Destination")
    elif Marks >= 60:
        print("First Class")
    elif Marks >= 50:
        print("Second Class")
    else:
        print("Fail")
def main():
    Marks = int(input("Enter the Number:"))

    Grade(Marks)
if __name__=="__main__":
    main()                        