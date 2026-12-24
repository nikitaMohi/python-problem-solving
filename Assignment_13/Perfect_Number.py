def ChkPerfect(No):
    Sum = 0
    for i in range(1, No):
      if No % i == 0:
        Sum = Sum + i
    return No > 0 and Sum == No

def main():
    No = int(input("Enter the Number:"))

    Result = ChkPerfect(No)

    if Result:
        print("perfect Number")
    else:
        print("Not Perfect Number")
if __name__=="__main__":
    main()    
    