Display = lambda No : No%5==0
    

def main():
    No1 = int(input("enter Number :\n"))
    iRet=Display(No1)
    print(iRet)


if __name__ == "__main__":
    main()