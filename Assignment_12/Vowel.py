def Vowel(Ch):
    if Ch in "aeiouAEIOU":
        print("Vowel")
    else:
        print("Consonent") 

def main():
    Ch = input("Enter the Character:")

    Vowel(Ch)

if __name__=="__main__":
    main()    

