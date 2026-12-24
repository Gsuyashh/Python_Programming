def Divisible():
    A = int(input("Enter Number\n"))

    if((A%3==0)and(A%5==0)):
        {
            print("It is Divisible by 3 & 5")
        }
    else:
        {
            print("It is not Divisible by 3 & 5")
        }
    

def main():
    Divisible()

if __name__ =="__main__":
    main()
    
