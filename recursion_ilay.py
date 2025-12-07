def factorial(num):
    if num < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if num == 0:
        return 1
    else:
        return num * factorial(num-1)

def add(x, y):
    if y == 1:
        return x + 1
    else:
        print(f"add({x}, {y-1})")
        return 1 + add(x, y-1)
#print(add(5, 5))

def mult(x, y):
    if y == 1:
        return x
    else:
        print(f"mult({x}, {y-1})")
        return add(x, mult(x, y-1))

#print(mult(3, 4))
def factorial2(num):
    if num < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if num == 0:
        return 1
    else:
        print(f"factorial2({num - 1})")
        return mult(num, factorial2(num - 1))

#print(factorial2(5))
