def Factorial(No1):
    Sum =1
    for i in range(1,No1+1,1):
                       Sum = i + Sum
    return Sum
                
                
def main():
    No = int(input("Enter Number :"))
    iRet = Factorial(No)
    print(iRet)

if __name__ == "__main__":
    main()