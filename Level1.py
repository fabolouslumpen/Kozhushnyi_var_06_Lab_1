import math

def calculate_high():
    try:
        s = float(input("enter the area of the triangle (S):"))
        a = float(input("enter the difference between the base and the height (a):"))

        if s <= 0:
            print("the area must be greater than 0")
            return

        discriminant = a**2+8*s

        h = (-a + math.sqrt(discriminant))/2

        print(f"height of the triangle is {round(h,2)}")

    except ValueError:
        print("error: enter a numeric value")

if __name__ == "__main__":
    calculate_high()