
Maximum = lambda No1, No2: No1 if No1 > No2 else No2

def main():
    Numbers = list(map(int, input("Enter numbers: ").split()))
    Ret = Maximum(Maximum, Numbers)
    print("Maximum:", Ret)

if __name__ == "__main__":
    main()

