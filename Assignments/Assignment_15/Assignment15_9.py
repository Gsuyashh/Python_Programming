Product = lambda No1, No2: No1 * No2

def main():
    Numbers = list(map(int, input("Enter numbers: ").split()))
    Ret = Product(Product, Numbers)
    print("Product:", Ret)

if __name__ == "__main__":
    main()

