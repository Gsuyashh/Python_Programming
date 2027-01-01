def DisplayPatt(No1):
    for i in range(1,No1+1,1):
                for j in range(1,No1+1,1):
                       print("*",end="\t")
                print("\n")
                
                
def main():
    No = int(input("Enter Number :"))
    DisplayPatt(No)

if __name__ == "__main__":
    main()