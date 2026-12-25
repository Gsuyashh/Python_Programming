def reverse_number():
    n = int(input("Enter a number: "))
    reverse = 0

    while n > 0:
        remainder = n % 10
        reverse = reverse * 10 + remainder
        n = n // 10

    print("Reverse of number:", reverse)


if __name__ == "__main__":
    reverse_number()