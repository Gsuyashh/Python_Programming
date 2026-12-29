Divisible = lambda No: No % 3 == 0 and No % 5 == 0

def main():
    Numbers = list(map(int, input("Enter numbers: ").split()))
    Ret = list(filter(Divisible, Numbers))
    print("Divisible by 3 and 5:", Ret)


if __name__ == "__main__":
    main()

