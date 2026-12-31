def Display(No):
    for i in range(1,No+1,1):
            print("*\t",end="\t")
        

def main():
    No1 = int(input("enter Number :\t"))
    Display(No1)

if __name__ == "__main__":
    main()