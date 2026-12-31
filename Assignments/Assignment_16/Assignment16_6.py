def CheckNum(No):
    if(No<0):
            print("It is Negative Number")
        
    elif(No>0):
            print("It is Positive Number")
        
    else:
            print("It is Negative Number")
        
    
def main():
    No1 = int(input("enter Number :\n"))

    CheckNum(No1)

if __name__ == "__main__":
    main()