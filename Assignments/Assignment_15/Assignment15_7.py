Length = lambda Str: len(Str) > 5


def main():
    Strings = input("Enter strings: ").split()
    Ret = list(filter(Length, Strings))
    print("Strings:", Ret)

if __name__ == "__main__":
    main()

