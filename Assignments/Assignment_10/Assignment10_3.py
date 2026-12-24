def Divisible():
    A = int(input("Enter Number\n"))
    Fact=1
    for i in range(1,A+1,1):
        Fact=i*Fact
    print(Fact)
    

def main():
    Divisible()

if __name__ =="__main__":
    main()
    
