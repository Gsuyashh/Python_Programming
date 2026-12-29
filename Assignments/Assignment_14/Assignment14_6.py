Odd = lambda No : No % 2 != 0

def main():
    No =int(input("Enter Number"))
    iRet = Odd(No)
    print(iRet)

if __name__ == "__main__":
    main()