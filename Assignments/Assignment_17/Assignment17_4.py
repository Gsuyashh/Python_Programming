def Prime(No1):
    for i in range(2,No1,1):
                       if(No1%i!=0):
                               print("It is Prime")
                               break
                       elif(No1%i==0):
                               print("It is Not Prime")
                               break
                
                
def main():
    No = int(input("Enter Number :"))
    Prime(No)
    

if __name__ == "__main__":
    main()