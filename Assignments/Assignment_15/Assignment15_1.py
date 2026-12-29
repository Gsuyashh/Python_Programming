Square = lambda No: No * No

def main():
    Numbers = list(map(int, input("Enter numbers: ").split()))
    Ret = list(map(Square, Numbers))
    print("Squares:", Ret)

if __name__ == "__main__":
    main()

