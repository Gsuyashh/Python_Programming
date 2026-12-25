def main():
    num = int(input("Enter a number: "))

    binary = bin(num)[2:]

    print("Binary Equivalent:", binary)


if __name__ == "__main__":
    main()