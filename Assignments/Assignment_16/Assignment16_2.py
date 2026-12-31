ChkNum = lambda No : No %2 == 0

def main():
    No1 = int(input("Enter Number :"))
    iRet= ChkNum(No1)
    if(iRet == True):
        print("Even Number")
    else:
        print("Odd Number")
    



if __name__ == "__main__":
    main()