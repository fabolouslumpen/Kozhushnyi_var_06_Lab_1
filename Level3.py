def fibonacci():
    try:
        n = int(input("type n: "))

        if n <= 0:
            print("the value of m must be greater than 0")
            return
        a, b = 0, 1

        if n == 0:
            result = a
        elif n == 1:
            result = b
        else:
            for i in range(2, n+1):
                a, b = b, a+b
            result = b

        print(result)

    except ValueError:
        print("error: only integers!")

if __name__ == "__main__":
    fibonacci()