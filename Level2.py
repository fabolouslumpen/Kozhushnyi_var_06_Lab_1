def check_divisibility():
    try:
        n = int(input("type n: "))
        a = int(input("type a: "))
        b = int(input("type b: "))

        if a == 0 or b == 0:
            print("error: division by zero")
            return

        if n % a == 0 and n % b == 0:
            print("YES")
        else:
            print("NO")

    except ValueError:
        print("error: only integers!")

if __name__ == "__main__":
    check_divisibility()