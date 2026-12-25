def main():
    ch = input("Enter one character: ")

    if ch.lower() in 'aeiou':
        print("Vowel")
    else:
        print("Consonant")


if __name__ == "__main__":
    main()