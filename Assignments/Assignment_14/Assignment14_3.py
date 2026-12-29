MaxNumber = lambda No1,No2 : No1 if No1 > No2 else  No2

def main():
    No1 =int(input("Enter first Number"))
    No2 =int(input("Enter second Number"))
    iRet = MaxNumber(No1,No2)
    print("MaxNumber number is :",iRet)

if __name__ == "__main__":
    main()