Even = lambda No: No % 2 == 0

def main():
    Numbers = list(map(int, input("Enter numbers: ").split()))
    Ret = list(filter(Even, Numbers))
    print("Even numbers:", Ret)
    
if __name__ == "__main__":
    main()

