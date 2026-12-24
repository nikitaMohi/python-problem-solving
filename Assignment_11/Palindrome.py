def ChkPalindrome(No):
    Original = No
    Rev = 0
    while No > 0:
       Digits = No % 10
       Rev = Rev * 10 + Digits
       No = No // 10
    return Original == Rev  

def main():
    No = int(input("Enter the Number:"))

    Result = ChkPalindrome(No)

    if Result:
        print("Palindrome")
    else:
        print("Not Palindrome")    

if __name__=="__main__":
    main()