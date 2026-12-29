LargestNum = lambda No1,No2,No3 : max(No1,No2,No3) 

def main():
    No1 =int(input("Enter first Number"))
    No2 =int(input("Enter second Number"))
    No3 =int(input("Enter Third Number"))
    iRet = LargestNum(No1,No2,No3)
    print("Largest number is :",iRet)

if __name__ == "__main__":
    main()