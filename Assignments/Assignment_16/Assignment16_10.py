def DisplayLength(name):
    length = len(name)
    return length

def main():
    str = input("Enter String : \n")
    iRet=DisplayLength(str)
    print("Length is :",iRet)

if __name__ == "__main__":
    main()