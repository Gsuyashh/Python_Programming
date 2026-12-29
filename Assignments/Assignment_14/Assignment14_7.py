Divisible = lambda No : No % 5 == 0

def main():
    No =int(input("Enter Number"))
    iRet = Divisible(No)
    print(iRet)

if __name__ == "__main__":
    main()