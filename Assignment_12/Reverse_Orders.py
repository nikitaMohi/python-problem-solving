def Numbers(No):
    for i in range(No,0,-1):
        print(i)
def main():
    No = int(input("Enter the Number:"))

    Numbers(No)

if __name__=="__main__":
    main()