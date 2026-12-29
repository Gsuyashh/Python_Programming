
Addition = lambda No1, No2: No1 + No2

def main():
    Numbers = list(map(int, input("Enter numbers: ").split()))
    Ret = Addition(Numbers)
    print("Addition:", Ret)

if __name__ == "__main__":
    main()

