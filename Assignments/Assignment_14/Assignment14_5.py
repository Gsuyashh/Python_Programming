Even = lambda No : No % 2 == 0

def main():
    No =int(input("Enter Number"))
    iRet = Even(No)
    print(iRet)

if __name__ == "__main__":
    main()