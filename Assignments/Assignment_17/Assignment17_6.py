def Display(No1):
    i=1

    while i <= No1:
        j = i
        while j <= No1:
            print("*", end= "\t")
            j = j+1
        
        print()
        i = i+1
    
                        
                
def main():
    No = int(input("Enter Number :"))
    Display(No)
    

if __name__ == "__main__":
    main()