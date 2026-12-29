Minimum = lambda No1, No2: No1 if No1 < No2 else No2

def main():
    Numbers = list(map(int, input("Enter numbers: ").split()))
    Ret = Minimum(Minimum, Numbers)
    print("Minimum:", Ret)

if __name__ == "__main__":
    main()

