def sum_of_digits():
    number = int(input("Enter a number: "))
    total = 0

    while number > 0:
        digit = number % 10
        total = total + digit
        number = number // 10

    print("Sum of digits:", total)


if __name__ == "__main__":
    sum_of_digits()