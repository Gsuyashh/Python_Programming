
CountEven = lambda No: No % 2 == 0
def main():
    Numbers = list(map(int, input("Enter numbers: ").split()))
    Ret = len(list(filter(CountEven, Numbers)))
    print("Count of even numbers:", Ret)

    

if __name__ == "__main__":
    main()

